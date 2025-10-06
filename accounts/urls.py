from django.urls import path
from .views import AppLoginView, AppLogoutView, user_management


urlpatterns = [
    path('login/', AppLoginView.as_view(), name='login'),
    path('logout/', AppLogoutView.as_view(), name='logout'),  # POST only in template
    path('users/', user_management, name='user_management'),
]


