from django.db import models
from django.urls import reverse


class User(models.Model):
    """ Форма пользователя """
    name = models.CharField(max_length=20)
    surname = models.TextField(max_length=30)
    email = models.EmailField(unique=True)
    password = models.TextField(max_length=255)

    class Meta():
        db_table = 'users'

    def get_absolute_url(self):
        return reverse('user-detail-view', args=[str(self.id)])


class Delivery(models.Model):
    """ Форма заказа """
    adress = models.CharField(max_length=50)
    date = models.DateTimeField()
    weight = models.IntegerField()
    description = models.TextField(max_length=255, blank=True)
    active = models.BooleanField(null=True, default=True)

    class Meta():
        db_table = 'orders'

    def get_absolute_url(self):
        return reverse('delivery-detail-view', args=[str(self.id)])
