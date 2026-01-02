from django.db import models


class User(models.Model):
    name = models.CharField('Имя', max_length=20)
    surname = models.TextField('Фамилия', max_length=30)
    email = models.EmailField('email')
    password = models.TextField('Пароль')

    class Meta():
        db_table = 'Users'
