from django.apps import AppConfig
from django.db.models.signals import post_migrate


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        # Create default groups after auth tables exist
        def create_groups(sender, **kwargs):
            from django.contrib.auth.models import Group
            for name in ['Admin', 'Manager', 'Security Officer']:
                Group.objects.get_or_create(name=name)

        post_migrate.connect(create_groups, dispatch_uid='accounts.create_default_groups')