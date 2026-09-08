from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator


class User(models.Model):
    """ User form """

    name = models.CharField(
        max_length=20,
        verbose_name='Имя',
        validators=[
            RegexValidator(
                regex=r'^[а-яА-ЯёЁa-zA-Z\s]+$',
                message='Имя может содержать только буквы и пробелы',
            )
        ],
        error_messages={
            'required': 'Имя обязательно для заполнения',
            'max_length': 'Имя не должно превышать 20 символов',
            'blank': 'Имя не может быть пустым',
        }
    )

    surname = models.CharField(
        max_length=30,
        verbose_name='Фамилия',
        validators=[
            RegexValidator(
                regex=r'^[а-яА-ЯёЁa-zA-Z\s]+$',
                message='Имя может содержать только буквы и пробелы',
            )
        ],
        error_messages={
            'required': 'Фамилия обязательно для заполнения',
            'max_length': 'Фамилия не должна превышать 30 символов',
        }
    )

    email = models.EmailField(
        unique=True,
        verbose_name='Email',
        error_messages={
            'required': 'Email обязателен',
            'invalid': 'Введите корректный email',
            'unique': 'Пользователь с таким email уже зарегистрирован',
        }
    )

    password = models.CharField(
        max_length=256,
        verbose_name='Пароль',
        validators=[
            MinLengthValidator(
                8, message='Пароль должен содержать минимум 8 символов'),
        ]
    )

    class Meta():
        verbose_name = 'пользователь'
        verbose_name_plural = 'пользователи'
        db_table = 'users'

    def get_absolute_url(self):
        return reverse('user-detail-view', args=[str(self.id)])

    def clean(self):
        super().clean()

        if self.name and len(self.name) < 3:
            raise ValidationError({'name': 'Имя содержать минимум 3 символа'})

        if self.surname and len(self.surname) < 3:
            raise ValidationError(
                {'surname': 'Фамилия должна содержать минимум 3 символа'})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} {self.surname}"


class Delivery(models.Model):
    """ Delivery form """

    DELIVERY_STATUS = [
        ('pending', 'Ожидает'),
        ('in_progress', 'В пути'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменен'),
    ]

    adress = models.CharField(
        max_length=50,
        verbose_name='Адрес',
        error_messages={
            'required': 'Адрес доставки обязателен к заполнению',
            'max_length': 'Адрес не должен превышать 50 символов',
        }
    )

    date = models.DateTimeField(
        verbose_name='Дата и время доставки',
        null=True,
        blank=False
    )

    weight = models.IntegerField(
        verbose_name="Вес",
        null=True,
        blank=False
    )

    description = models.TextField(
        verbose_name="Описание",
        max_length=255,
        blank=True,
        null=True
    )

    active = models.BooleanField(
        verbose_name="Статус заказа",
        null=True,
        default=True
    )

    create_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Время создания"
    )

    class Meta():
        verbose_name = 'заказ'
        verbose_name_plural = 'заказы'
        db_table = 'orders'

    def __str__(self):
        return f"Заказ на адресс {self.adress}"

    def get_absolute_url(self):
        return reverse('delivery-detail-view', args=[str(self.id)])
