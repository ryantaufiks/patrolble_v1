from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.urls import reverse
from .models import PatrolLog, Site, PatrolRoute, Checkpoint
from django import forms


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


class PatrolRouteForm(forms.ModelForm):
    class Meta:
        model = PatrolRoute
        fields = ['site', 'name']


class CheckpointForm(forms.ModelForm):
    class Meta:
        model = Checkpoint
        fields = ['route', 'name', 'ibeacon_uuid', 'major', 'minor']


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

# Create your views here.
