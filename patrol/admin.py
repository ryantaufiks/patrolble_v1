from django.contrib import admin
from .models import Site, PatrolRoute, Checkpoint, PatrolLog


@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(PatrolRoute)
class PatrolRouteAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "site")
    list_filter = ("site",)


@admin.register(Checkpoint)
class CheckpointAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "route", "ibeacon_uuid", "major", "minor", "latitude", "longitude")
    list_filter = ("route",)
    search_fields = ("name", "ibeacon_uuid")


@admin.register(PatrolLog)
class PatrolLogAdmin(admin.ModelAdmin):
    list_display = ("id", "checkpoint", "officer", "timestamp")
    list_filter = ("officer", "checkpoint")

# Register your models here.
