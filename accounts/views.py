from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import user_passes_test, login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group
from django import forms


class AppLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True


class AppLogoutView(LogoutView):
    next_page = reverse_lazy('login')


def is_admin(user):
    return user.is_superuser or user.groups.filter(name='Admin').exists()


class CreateUserForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=(('Manager', 'Manager'), ('Security Officer', 'Security Officer')))


@login_required
@user_passes_test(is_admin)
def user_management(request):
    created = None
    if request.method == 'POST':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            user, created = User.objects.get_or_create(username=username)
            if created:
                user.set_password(password)
                user.save()
                group = Group.objects.get(name=role)
                user.groups.add(group)
            return redirect('user_management')
    else:
        form = CreateUserForm()
    users = User.objects.all().select_related()
    return render(request, 'accounts/user_management.html', {'form': form, 'users': users, 'created': created})

# Create your views here.
