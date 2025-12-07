from django.shortcuts import render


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
