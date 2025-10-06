from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy


class AppLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class AppLogoutView(LogoutView):
    next_page = reverse_lazy('login')

# Create your views here.
