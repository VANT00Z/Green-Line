from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """Расширенная модель профиля пользователя"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    first_name = models.CharField('Имя', max_length=100)
    last_name = models.CharField('Фамилия', max_length=100)
    address = models.TextField('Адрес', max_length=500)
    
    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'
    
    def __str__(self):
        return f'{self.first_name} {self.last_name} ({self.user.username})'


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Автоматическое создание профиля при создании пользователя"""
    if created:
        UserProfile.objects.create(user=instance)


class Product(models.Model):
    """Модель товара (тип перерабатываемого материала)"""
    CATEGORY_CHOICES = [
        ('plastic', 'Пластик'),
        ('paper', 'Бумага'),
        ('glass', 'Стекло'),
        ('metal', 'Металл'),
        ('electronics', 'Электроника'),
        ('organic', 'Органические отходы'),
        ('other', 'Другое'),
    ]
    
    name = models.CharField('Название', max_length=200)
    description = models.TextField('Описание', max_length=1000, blank=True, null=True)
    category = models.CharField('Категория', max_length=20, choices=CATEGORY_CHOICES, default='other')
    price_per_unit = models.DecimalField('Цена за единицу (руб.)', max_digits=10, decimal_places=2, default=0.00)
    unit = models.CharField('Единица измерения', max_length=50, default='кг', help_text='кг, шт, л и т.д.')
    image = models.ImageField('Изображение', upload_to='products/', blank=True, null=True)
    is_active = models.BooleanField('Активен', default=True, help_text='Отображается ли товар на сайте')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)
    
    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'{self.name} ({self.get_category_display()})'


class Order(models.Model):
    """Модель заказа"""
    STATUS_CHOICES = [
        ('pending', 'В обработке'),
        ('confirmed', 'Подтвержден'),
        ('in_progress', 'В процессе'),
        ('completed', 'Завершен'),
        ('cancelled', 'Отменен'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='Пользователь')
    products = models.ManyToManyField(Product, through='OrderItem', related_name='orders', verbose_name='Товары')
    order_date = models.DateTimeField('Дата заказа', auto_now_add=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='pending')
    order_data = models.JSONField('Данные о заказе', default=dict, help_text='Детальная информация о заказе')
    additional_info = models.TextField('Дополнительная информация', blank=True, null=True, max_length=1000)
    
    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-order_date']
    
    def __str__(self):
        return f'Заказ #{self.id} от {self.user.username} ({self.get_status_display()})'


class OrderItem(models.Model):
    """Промежуточная модель для связи заказа и товаров"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items', verbose_name='Товар')
    quantity = models.DecimalField('Количество', max_digits=10, decimal_places=2, default=1.0)
    price = models.DecimalField('Цена за единицу', max_digits=10, decimal_places=2)
    
    class Meta:
        verbose_name = 'Элемент заказа'
        verbose_name_plural = 'Элементы заказа'
    
    def __str__(self):
        return f'{self.product.name} x {self.quantity}'
    
    @property
    def total_price(self):
        """Общая стоимость элемента заказа"""
        return self.quantity * self.price
