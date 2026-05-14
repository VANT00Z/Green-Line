from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import User, Delivery

import hashlib
import json
from django.db import transaction
from datetime import date


today = date.today()


def index(request):
    """Главная страница"""
    return render(request, 'main/index.html')


def delivery(request):
    """Страница доставки"""
    return render(request, 'main/delivery.html')


def information(request):
    """Страница статистики"""
    with open('static/json/info.json', 'r', encoding='utf-8') as json_file:
        info = json.load(json_file)
    return render(request, 'main/information.html', {'info': info})


def contacts(request):
    """Страница контактов"""
    return render(request, 'main/contacts.html')


def exInfo(request):
    """Страница дополнительной информации"""
    return render(request, 'main/ex_info.html')


def custom_page_not_found_view(request, exception):
    """Ошибка 404"""
    return render(request, "main/404.html", {}, status=404)


""" Регистрация / Авторизация """


def registration(request):
    if request.method == 'POST':
        name = request.POST.get('register-name')
        surname = request.POST.get('register-surname')
        email = request.POST.get('register-email')
        password = request.POST.get('register-password')
        ex_password = request.POST.get('register-rep-password')

        if not all([name, surname, email, password]):
            response = {
                'success': 'False',
                'message': 'Не все поля заполнены'
            }
            return JsonResponse(response)
        elif password != ex_password:
            response = {
                'success': 'False',
                'message': 'Пароли должны быть одинаковыми'
            }
            return JsonResponse(response)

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

                user.save()

            print(f'New registration: {name, surname}')
            return redirect('main:delivery')

        except Exception as e:
            print(f'Произошла ошибка: {str(e)}')
            response = {
                'success': 'False',
                'message': 'Ошибка сервера'
            }
            return JsonResponse(response)
            # print(f'Произошла ошибка: {str(e)}')
            # return redirect('main:index')

    return redirect('main:index')


def authorization(request):
    if request.method == 'POST':
        in_mail = request.POST.get('auth-mail')
        in_password = request.POST.get('auth-password')
        hashed_password = hashlib.sha256(
            in_password.encode()).hexdigest()

        try:
            in_mail = User.objects.get(email=in_mail)
            in_password = User.objects.get(password=hashed_password)
        except:
            response = {
                'success': 'False',
                'message': 'Указаны неверные данные'
            }
            return JsonResponse(response)
        return redirect('main:delivery')

    return redirect('main:index')


def setCookie(request, user, value):
    # responce = None
    # set_cookie(user_id=user, value=value, max_age=3600, httponly=True)
    pass


def checkAuth(request):
    pass


""" Доставка/История/Активные """


def makeOrder(request):
    if request.method == 'POST':
        adress = request.POST.get('delivery-adress')
        date = request.POST.get('delivery-date')
        weight = request.POST.get('delivery-weight')
        description = request.POST.get('delivery-description')

        if not all([adress, date, weight]):
            print('Not all inputs passed')
            return redirect('main:delivery')

        try:
            with transaction.atomic():
                order = Delivery.objects.create(
                    adress=adress,
                    date=date,
                    weight=weight,
                    description=description,
                    active=True
                )
                order.save()
            print('New order')
            return redirect('main:delivery')
        except Exception as e:
            print(f'Ошибка: {e}')
            return redirect('main:delivery')
    else:
        return redirect('main:index')


def History(request):
    """ Просмотр истории """
    if request.method == 'POST':
        return redirect('main:delivery')


def Active(request):
    """ Просмотр активных """
    if request.method == 'POST':
        return redirect('main:delivery')
