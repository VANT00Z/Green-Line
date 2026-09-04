from django.contrib import admin
from django.apps import AppConfig
from .models import User


class appConfig(AppConfig):
    name = "Green Line"
    verbose_name = "Green Line"

    def __str__(self):
        return self.name


@admin.register(User)
class AdminUser(admin.ModelAdmin):
    fieldsets = ((), {'fields': ('name')})