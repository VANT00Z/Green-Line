from django.db import models
from django.urls import reverse


class User(models.Model):
    """ Форма пользователя """
    name = models.CharField('Имя', max_length=20)
    surname = models.TextField('Фамилия', max_length=30)
    email = models.EmailField('email', unique=True)
    password = models.TextField('Пароль', max_length=255)

    class Meta():
        db_table = 'users'

    def get_absolute_url(self):
        return reverse('user-detail-view', args=[str(self.id)])


class Delivery(models.Model):
    """ Форма заказа """
    address = models.CharField('Адрес', max_length=50)
    date = models.DateField('Дата доставки')
    time = models.TimeField('Время доставки')
    weight = models.IntegerField('Приблизительный вес', max_length=4)
    description = models.TextField('Описание')

    class Meta():
        db_table = 'orders'

    def get_absolute_url(self):
        return reverse('delivery-detail-view', args=[str(self.id)])
