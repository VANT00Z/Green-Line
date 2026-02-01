from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import User

import hashlib  # Для хеширования паролей
from django.db import transaction
from django.contrib import messages


def index(request):
    """Главная страница"""
    return render(request, 'main/index.html')


def delivery(request):
    """Страница доставки"""
    return render(request, 'main/delivery.html')


def information(request):
    """Страница статистики"""
    return render(request, 'main/information.html')


def contacts(request):
    """Страница контактов"""
    return render(request, 'main/contacts.html')


def ex_info(request):
    """Страница дополнительной информации"""
    return render(request, 'main/ex_info.html')


def custom_page_not_found_view(request, exception):
    """Ошибка 404"""
    return render(request, "main/404.html", {}, status=404)


""" Регистрация / Авторизация """


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        surname = request.POST.get('surname')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if not all([name, surname, email, password]):
            messages.error(request, 'Пожалуйста, заполните все поля')
            return redirect('main:index')

        try:
            hashed_password = hashlib.sha256(
                password.encode()).hexdigest()  # Хеширование пароля

            with transaction.atomic():
                user = User.objects.create(
                    name=name,
                    surname=surname,
                    email=email,
                    password=hashed_password
                )

            messages.success(request, 'Регистрация прошла успешно!')
            return redirect('delivery')

        except Exception as e:
            messages.error(request, f'Произошла ошибка: {str(e)}')
            return redirect('main:index')

    return redirect('main:index')


""" Доставка/История/Активные """
