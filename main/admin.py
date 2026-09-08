from django.contrib import admin
from django.apps import AppConfig
from .models import User, Delivery


class appConfig(AppConfig):
    name = "Green Line"
    verbose_name = "Green Line"

    def __str__(self):
        return self.name


@admin.register(User)
class AdminUser(admin.ModelAdmin):
    fieldsets = (
        ('Информация пользователя', {
            'fields': ('name', 'surname', 'email', 'password')
        }),
    )

    list_display = ('id', 'name', 'surname', 'email')
    search_fields = ('name', 'surname', 'email')


@admin.register(Delivery)
class AdminDelivery(admin.ModelAdmin):
    fieldsets = (
        ('Информация курьера', {
            'fields': ('adress', 'date', 'description')
        }),

        ('Общая информация о заказе', {
            'fields': ('weight', 'active'),
        }),
    )
    list_display = ('id', 'adress', 'description', 'date', 'weight', 'active')
    list_filter = ('active', )


admin.site.site_header = "Админ панель"
admin.site.index_title = "Добро пожаловать"
