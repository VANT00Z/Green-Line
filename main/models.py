from django.db import models

# Создание таблицы на основе класса
class Registration(models.Model):
    name = models.TextField()
    surname = models.TextField()
    email = models.EmailField()
    # password = models.TextField()