from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group


class Command(BaseCommand):
    help = "Create initial superuser, manager, and officer accounts with groups"

    def add_arguments(self, parser):
        parser.add_argument('--superuser', default='admin', help='Superuser username')
        parser.add_argument('--superpass', default='admin123', help='Superuser password')
        parser.add_argument('--manager', default='manager', help='Manager username')
        parser.add_argument('--officer', default='officer', help='Officer username')
        parser.add_argument('--password', default='password123', help='Password for manager/officer')

    def handle(self, *args, **opts):
        su_username = opts['superuser']
        su_password = opts['superpass']
        manager_username = opts['manager']
        officer_username = opts['officer']
        password = opts['password']

        # Ensure groups exist
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        manager_group, _ = Group.objects.get_or_create(name='Manager')
        officer_group, _ = Group.objects.get_or_create(name='Security Officer')

        # Superuser
        if not User.objects.filter(username=su_username).exists():
            User.objects.create_superuser(su_username, password=su_password, email='')
            self.stdout.write(self.style.SUCCESS(f'Created superuser {su_username} / {su_password}'))
        else:
            self.stdout.write(f'Superuser {su_username} already exists')

        # Manager
        manager, created = User.objects.get_or_create(username=manager_username)
        if created:
            manager.set_password(password)
            manager.save()
            manager.groups.add(manager_group)
            self.stdout.write(self.style.SUCCESS(f'Created manager {manager_username} / {password}'))
        else:
            self.stdout.write(f'Manager {manager_username} already exists')

        # Officer
        officer, created = User.objects.get_or_create(username=officer_username)
        if created:
            officer.set_password(password)
            officer.save()
            officer.groups.add(officer_group)
            self.stdout.write(self.style.SUCCESS(f'Created officer {officer_username} / {password}'))
        else:
            self.stdout.write(f'Officer {officer_username} already exists')

        self.stdout.write(self.style.SUCCESS('Seeding complete.'))


