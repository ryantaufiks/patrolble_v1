from django.urls import path
from .views import export_logs_csv, export_logs_pdf


urlpatterns = [
    path('logs.csv', export_logs_csv, name='export_logs_csv'),
    path('logs.pdf', export_logs_pdf, name='export_logs_pdf'),
]


