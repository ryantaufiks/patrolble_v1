from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone


class Site(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name


class PatrolRoute(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='routes')
    name = models.CharField(max_length=200)

    def __str__(self) -> str:
        return f"{self.site} - {self.name}"


class Checkpoint(models.Model):
    route = models.ForeignKey(PatrolRoute, on_delete=models.CASCADE, related_name='checkpoints')
    name = models.CharField(max_length=200)
    ibeacon_uuid = models.CharField(max_length=64)
    major = models.IntegerField(default=0)
    minor = models.IntegerField(default=0)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)

    class Meta:
        unique_together = ('route', 'ibeacon_uuid', 'major', 'minor')
        ordering = ['id']

    def __str__(self) -> str:
        return f"{self.name} ({self.ibeacon_uuid}:{self.major}/{self.minor})"


class PatrolLog(models.Model):
    checkpoint = models.ForeignKey(Checkpoint, on_delete=models.CASCADE, related_name='logs')
    officer = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='patrol_logs')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.officer} - {self.checkpoint} @ {self.timestamp}"


class PatrolSession(models.Model):
    officer = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='patrol_sessions')
    route = models.ForeignKey(PatrolRoute, on_delete=models.SET_NULL, null=True, blank=True)
    started_at = models.DateTimeField(default=timezone.now)
    ended_at = models.DateTimeField(null=True, blank=True)

    @property
    def is_active(self) -> bool:
        return self.ended_at is None

# Create your models here.
