from django.urls import path
from .views import export_logs_csv, export_logs_pdf, dashboard


urlpatterns = [
    path('', dashboard, name='reports_dashboard'),
    path('logs.csv', export_logs_csv, name='export_logs_csv'),
    path('logs.pdf', export_logs_pdf, name='export_logs_pdf'),
]


