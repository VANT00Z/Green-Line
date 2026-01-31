from django.shortcuts import render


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
    return render(request, "main/404.html", {}, status=404)


""" Регистрация / Авторизация """


def register(request):
    if request.method == 'POST':
        register_name = request.POST.get('name')
        register_surname = request.POST.get('surname')
        register_email = request.POST.get('email')
        register_password = request.POST.get('password')
        return delivery()
    else:
        pass
