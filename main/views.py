from django.shortcuts import render
from django.http import HttpResponseNotFound


def index(request):
    """Главная страница"""
    return render(request, 'main/index.html')


def delivery(request):
    """Страница доставки"""
    return render(request, 'main/delivery.html')


def statistics(request):
    """Страница статистики"""
    return render(request, 'main/statistics.html')


def contacts(request):
    """Страница контактов"""
    return render(request, 'main/contacts.html')


def ex_info(request):
    """Страница дополнительной информации"""
    return render(request, 'main/ex_info.html')


def custom_page_not_found_view(request, exception):
    return render(request, "main/404.html", {}, status=404)
