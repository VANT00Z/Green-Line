# from django.contrib import admin
# from django.utils.html import format_html
# from .models import UserProfile, Order, Product, OrderItem


# # Настройка заголовка админ-панели
# admin.site.site_header = "GreenLine - Административная панель"
# admin.site.site_title = "GreenLine Admin"
# admin.site.index_title = "Управление сайтом"


# @admin.register(UserProfile)
# class UserProfileAdmin(admin.ModelAdmin):
#     list_display = ('user', 'first_name', 'last_name', 'address')
#     list_filter = ['user__is_active']
#     search_fields = ('user__username', 'first_name', 'last_name', 'address')
#     readonly_fields = ['price']


# class OrderItemInline(admin.TabularInline):
#     """Инлайн для добавления товаров в заказ"""
#     model = OrderItem
#     extra = 1
#     fields = ('product', 'quantity', 'price')
#     readonly_fields = ['order_date']


# @admin.register(Order)
# class OrderAdmin(admin.ModelAdmin):
#     list_display = ('id', 'user', 'order_date', 'status', 'get_total_price', 'get_items_count', 'additional_info')
#     list_filter = ('status', 'order_date')
#     search_fields = ('user__username', 'additional_info')
#     readonly_fields = ('order_date')
#     date_hierarchy = 'order_date'
#     inlines = [OrderItemInline]
#     list_editable = ('status')  # Можно изменять статус прямо из списка
#     actions = ['mark_confirmed', 'mark_in_progress', 'mark_completed', 'mark_cancelled']

#     def get_total_price(self, obj):
#         """Вычисление общей стоимости заказа"""
#         total = sum(item.total_price for item in obj.items.all())
#         return format_html('<strong>{:.2f} руб.</strong>', total)
#     get_total_price.short_description = 'Общая стоимость'

#     def get_items_count(self, obj):
#         """Количество товаров в заказе"""
#         count = obj.items.count()
#         return f'{count} шт.'
#     get_items_count.short_description = 'Товаров'

#     @admin.action(description='Отметить как подтвержденные')
#     def mark_confirmed(self, request, queryset):
#         updated = queryset.update(status='confirmed')
#         self.message_user(request, f'{updated} заказов отмечено как подтвержденные.')

#     @admin.action(description='Отметить как в процессе')
#     def mark_in_progress(self, request, queryset):
#         updated = queryset.update(status='in_progress')
#         self.message_user(request, f'{updated} заказов отмечено как в процессе.')

#     @admin.action(description='Отметить как завершенные')
#     def mark_completed(self, request, queryset):
#         updated = queryset.update(status='completed')
#         self.message_user(request, f'{updated} заказов отмечено как завершенные.')

#     @admin.action(description='Отметить как отмененные')
#     def mark_cancelled(self, request, queryset):
#         updated = queryset.update(status='cancelled')
#         self.message_user(request, f'{updated} заказов отмечено как отмененные.')


# @admin.register(Product)
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('name', 'category', 'price_per_unit', 'unit', 'is_active', 'image_preview', 'created_at')
#     list_filter = ('category', 'is_active', 'created_at')
#     search_fields = ('name', 'description')
#     readonly_fields = ('created_at', 'updated_at', 'image_preview')
#     list_editable = ('is_active',)  # Можно изменять статус прямо из списка
#     actions = ['make_active', 'make_inactive']
#     fieldsets = (
#         ('Основная информация', {
#             'fields': ('name', 'description', 'category', 'is_active')
#         }),
#         ('Цена и единицы измерения', {
#             'fields': ('price_per_unit', 'unit')
#         }),
#         ('Изображение', {
#             'fields': ('image', 'image_preview')
#         }),
#         ('Даты', {
#             'fields': ('created_at', 'updated_at'),
#             'classes': ('collapse',)
#         }),
#     )

#     def image_preview(self, obj):
#         """Превью изображения в админке"""
#         if obj.image:
#             return format_html(
#                 '<img src="{}" style="max-height: 100px; max-width: 100px; border-radius: 5px;" />',
#                 obj.image.url
#             )
#         return format_html('<span style="color: #999;">Нет изображения</span>')
#     image_preview.short_description = 'Превью'

#     @admin.action(description='Активировать выбранные товары')
#     def make_active(self, request, queryset):
#         """Массовое действие: активировать товары"""
#         updated = queryset.update(is_active=True)
#         self.message_user(request, f'{updated} товаров активировано.')

#     @admin.action(description='Деактивировать выбранные товары')
#     def make_inactive(self, request, queryset):
#         """Массовое действие: деактивировать товары"""
#         updated = queryset.update(is_active=False)
#         self.message_user(request, f'{updated} товаров деактивировано.')


# @admin.register(OrderItem)
# class OrderItemAdmin(admin.ModelAdmin):
#     list_display = ('order', 'product', 'quantity', 'price', 'total_price')
#     list_filter = ('order__status', 'order__order_date')
#     search_fields = ('order__user__username', 'product__name')
#     readonly_fields = ('total_price',)
