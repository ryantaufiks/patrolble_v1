from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.urls import reverse
from .models import PatrolLog, Site, PatrolRoute, Checkpoint
from django import forms
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.utils import timezone


@login_required
def officer_dashboard(request):
    logs = PatrolLog.objects.filter(officer=request.user).order_by('-timestamp')[:20]
    return render(request, 'patrol/officer_dashboard.html', {'logs': logs})


@login_required
def ble_scan_placeholder(request):
    return render(request, 'patrol/ble_scan.html')


def is_manager_or_admin(user):
    return user.is_superuser or user.groups.filter(name__in=['Admin', 'Manager']).exists()


class SiteForm(forms.ModelForm):
    class Meta:
        model = Site
        fields = ['name', 'address']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900',
                'placeholder': 'Site name',
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900',
                'rows': 6,
                'placeholder': 'Optional address',
            }),
        }


class PatrolRouteForm(forms.ModelForm):
    class Meta:
        model = PatrolRoute
        fields = ['site', 'name']
        widgets = {
            'site': forms.Select(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900'}),
            'name': forms.TextInput(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900'}),
        }


class CheckpointForm(forms.ModelForm):
    class Meta:
        model = Checkpoint
        fields = ['route', 'name', 'ibeacon_uuid', 'major', 'minor', 'latitude', 'longitude']
        widgets = {
            'route': forms.Select(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900'}),
            'name': forms.TextInput(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900'}),
            'ibeacon_uuid': forms.TextInput(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900', 'id': 'id_ibeacon_uuid'}),
            'major': forms.NumberInput(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900', 'id': 'id_major'}),
            'minor': forms.NumberInput(attrs={'class': 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900', 'id': 'id_minor'}),
            'latitude': forms.HiddenInput(attrs={'id': 'id_latitude'}),
            'longitude': forms.HiddenInput(attrs={'id': 'id_longitude'}),
        }


@login_required
@user_passes_test(is_manager_or_admin)
def site_list_create(request):
    if request.method == 'POST':
        form = SiteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('site_list')
    else:
        form = SiteForm()
    sites = Site.objects.all()
    return render(request, 'patrol/site_list.html', {'form': form, 'sites': sites})


@login_required
@user_passes_test(is_manager_or_admin)
def route_list_create(request):
    if request.method == 'POST':
        form = PatrolRouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('route_list')
    else:
        form = PatrolRouteForm()
    routes = PatrolRoute.objects.select_related('site').all()
    return render(request, 'patrol/route_list.html', {'form': form, 'routes': routes})


@login_required
@user_passes_test(is_manager_or_admin)
def checkpoint_list_create(request):
    if request.method == 'POST':
        form = CheckpointForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('checkpoint_list')
    else:
        form = CheckpointForm()
    checkpoints = Checkpoint.objects.select_related('route', 'route__site').all()
    return render(request, 'patrol/checkpoint_list.html', {'form': form, 'checkpoints': checkpoints})


@login_required
def api_checkpoints(request):
    qs = Checkpoint.objects.select_related('route', 'route__site')
    data = []
    for c in qs:
        last_log = c.logs.order_by('-timestamp').first()
        data.append({
            'id': c.id,
            'name': c.name,
            'ibeacon_uuid': c.ibeacon_uuid,
            'major': c.major,
            'minor': c.minor,
            'route': c.route.name,
            'site': c.route.site.name,
            'latitude': float(c.latitude) if c.latitude is not None else None,
            'longitude': float(c.longitude) if c.longitude is not None else None,
            'last_log': {
                'timestamp': last_log.timestamp.isoformat() if last_log else None,
                'officer': last_log.officer.username if last_log else None,
            }
        })
    return JsonResponse({'checkpoints': data})


@login_required
@require_POST
def api_log_checkpoint(request):
    checkpoint_id = request.POST.get('checkpoint_id')
    # Optional GPS-based log: accept lat/lng sent from client for future use
    lat = request.POST.get('latitude')
    lng = request.POST.get('longitude')
    try:
        checkpoint = Checkpoint.objects.get(pk=checkpoint_id)
    except Checkpoint.DoesNotExist:
        return JsonResponse({'error': 'Invalid checkpoint'}, status=400)
    log = PatrolLog.objects.create(checkpoint=checkpoint, officer=request.user)
    return JsonResponse({'ok': True, 'log_id': log.id, 'timestamp': log.timestamp.isoformat()})


@login_required
def api_routes_geo(request):
    routes = []
    for route in PatrolRoute.objects.select_related('site').prefetch_related('checkpoints'):
        coords = []
        for c in route.checkpoints.all():
            if c.latitude is not None and c.longitude is not None:
                coords.append([float(c.latitude), float(c.longitude)])
        routes.append({
            'id': route.id,
            'name': route.name,
            'site': route.site.name,
            'coords': coords,
        })
    return JsonResponse({'routes': routes})

# Create your views here.
