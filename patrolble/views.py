from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from patrol.models import Site, PatrolRoute, Checkpoint, PatrolLog


def home(request):
    site_count = Site.objects.count()
    route_count = PatrolRoute.objects.count()
    checkpoint_count = Checkpoint.objects.count()
    log_count = PatrolLog.objects.count()
    recent_logs = PatrolLog.objects.select_related('checkpoint__route__site', 'officer').order_by('-timestamp')[:6]
    return render(
        request,
        'home.html',
        {
            'metrics': {
                'sites': site_count,
                'routes': route_count,
                'checkpoints': checkpoint_count,
                'logs': log_count,
            },
            'recent_logs': recent_logs,
        },
    )


