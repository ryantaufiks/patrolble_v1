from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import PatrolLog


@login_required
def officer_dashboard(request):
    logs = PatrolLog.objects.filter(officer=request.user).order_by('-timestamp')[:20]
    return render(request, 'patrol/officer_dashboard.html', {'logs': logs})


@login_required
def ble_scan_placeholder(request):
    return render(request, 'patrol/ble_scan.html')

# Create your views here.
