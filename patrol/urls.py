from django.urls import path
from .views import officer_dashboard, ble_scan_placeholder


urlpatterns = [
    path('officer/', officer_dashboard, name='officer_dashboard'),
    path('officer/scan/', ble_scan_placeholder, name='ble_scan'),
]


