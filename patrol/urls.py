from django.urls import path
from .views import (
    officer_dashboard,
    ble_scan_placeholder,
    site_list_create,
    route_list_create,
    checkpoint_list_create,
)


urlpatterns = [
    path('officer/', officer_dashboard, name='officer_dashboard'),
    path('officer/scan/', ble_scan_placeholder, name='ble_scan'),
    path('sites/', site_list_create, name='site_list'),
    path('routes/', route_list_create, name='route_list'),
    path('checkpoints/', checkpoint_list_create, name='checkpoint_list'),
]


