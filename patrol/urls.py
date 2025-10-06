from django.urls import path
from .views import (
    officer_dashboard,
    ble_scan_placeholder,
    site_list_create,
    route_list_create,
    checkpoint_list_create,
    api_checkpoints,
    api_log_checkpoint,
    api_routes_geo,
    api_start_session,
    api_end_session,
    api_route_checkpoints,
)


urlpatterns = [
    path('officer/', officer_dashboard, name='officer_dashboard'),
    path('officer/scan/', ble_scan_placeholder, name='ble_scan'),
    path('sites/', site_list_create, name='site_list'),
    path('routes/', route_list_create, name='route_list'),
    path('checkpoints/', checkpoint_list_create, name='checkpoint_list'),
    path('api/checkpoints/', api_checkpoints, name='api_checkpoints'),
    path('api/log/', api_log_checkpoint, name='api_log_checkpoint'),
    path('api/routes_geo/', api_routes_geo, name='api_routes_geo'),
    path('api/session/start/', api_start_session, name='api_start_session'),
    path('api/session/end/', api_end_session, name='api_end_session'),
    path('api/route_checkpoints/', api_route_checkpoints, name='api_route_checkpoints'),
]


