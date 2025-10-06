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


def can_manage_users(user):
    return user.is_superuser or user.groups.filter(name__in=['Admin', 'Manager']).exists()


class CreateUserForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=())

    def __init__(self, *args, role_choices=(('Manager', 'Manager'), ('Security Officer', 'Security Officer')), **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['role'].choices = role_choices
        # Tailwind styling
        for name, field in self.fields.items():
            css = 'w-full px-3 py-2 rounded border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-900'
            if isinstance(field.widget, forms.PasswordInput):
                field.widget.attrs.update({'class': css})
            elif isinstance(field.widget, (forms.TextInput, forms.Select)):
                field.widget.attrs.update({'class': css})


@login_required
@user_passes_test(can_manage_users)
def user_management(request):
    created = None
    # Admins can create Manager or Officer; Managers only Officer
    allowed_roles = [('Security Officer', 'Security Officer')]
    if is_admin(request.user):
        allowed_roles = [('Manager', 'Manager'), ('Security Officer', 'Security Officer')]

    if request.method == 'POST':
        form = CreateUserForm(request.POST, role_choices=allowed_roles)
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
        form = CreateUserForm(role_choices=allowed_roles)
    users = User.objects.all().select_related()
    return render(request, 'accounts/user_management.html', {'form': form, 'users': users, 'created': created})

# Create your views here.
