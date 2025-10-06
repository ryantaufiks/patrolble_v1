from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        from django.contrib.auth.models import Group
        # Ensure default groups exist
        for name in ['Admin', 'Manager', 'Security Officer']:
            Group.objects.get_or_create(name=name)