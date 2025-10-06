from django.http import HttpResponse
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils import timezone
import csv
from patrol.models import PatrolLog
from django.shortcuts import render


def is_manager_or_admin(user):
    return user.is_superuser or user.groups.filter(name__in=['Admin', 'Manager']).exists()


@login_required
@user_passes_test(is_manager_or_admin)
def export_logs_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="patrol_logs_{timezone.now().date()}.csv"'
    writer = csv.writer(response)
    writer.writerow(['Officer', 'Site', 'Route', 'Checkpoint', 'Timestamp'])
    for log in PatrolLog.objects.select_related('checkpoint__route__site', 'officer').order_by('timestamp'):
        writer.writerow([
            log.officer.username,
            log.checkpoint.route.site.name,
            log.checkpoint.route.name,
            log.checkpoint.name,
            timezone.localtime(log.timestamp).isoformat(),
        ])
    return response


@login_required
@user_passes_test(is_manager_or_admin)
def export_logs_pdf(request):
    # Lightweight placeholder PDF using ReportLab if installed
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
    except Exception:
        return HttpResponse('ReportLab not installed. Run: pip install reportlab', status=500)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="patrol_logs_{timezone.now().date()}.pdf"'

    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4
    y = height - 40
    p.setFont('Helvetica-Bold', 14)
    p.drawString(40, y, 'Patrol Logs')
    y -= 20
    p.setFont('Helvetica', 10)
    for log in PatrolLog.objects.select_related('checkpoint__route__site', 'officer').order_by('timestamp')[:1000]:
        line = f"{log.timestamp:%Y-%m-%d %H:%M} | {log.officer.username} | {log.checkpoint.route.site.name} / {log.checkpoint.route.name} / {log.checkpoint.name}"
        if y < 40:
            p.showPage()
            y = height - 40
            p.setFont('Helvetica', 10)
        p.drawString(40, y, line[:110])
        y -= 14
    p.showPage()
    p.save()
    return response


@login_required
@user_passes_test(is_manager_or_admin)
def dashboard(request):
    logs = PatrolLog.objects.select_related('checkpoint__route__site', 'officer').order_by('-timestamp')[:100]
    return render(request, 'reports/dashboard.html', {'logs': logs})

# Create your views here.
