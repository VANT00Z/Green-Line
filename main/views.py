from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm


def index(request):
    """Главная страница"""
    login_form = UserLoginForm()
    registration_form = UserRegistrationForm()
    # Проверяем, нужно ли открыть модальное окно входа (если есть параметр next)
    show_login_modal = request.GET.get('next') is not None
    return render(request, 'main/index.html', {
        'login_form': login_form,
        'registration_form': registration_form,
        'show_login_modal': show_login_modal,
        'next_url': request.GET.get('next', '/delivery')
    })


def register_view(request):
    """Обработка регистрации пользователя"""
    if request.user.is_authenticated:
        return redirect('main:index')
    
    login_form = UserLoginForm()
    # Получаем next из GET или POST запроса
    next_url = request.POST.get('next') or request.GET.get('next', '/delivery')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.first_name}! Регистрация прошла успешно.')
            # Перенаправляем на страницу, с которой пришел пользователь, или на delivery
            return redirect(next_url)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'main/index.html', {
        'registration_form': form,
        'login_form': login_form,
        'next_url': next_url
    })


def login_view(request):
    """Обработка авторизации пользователя"""
    if request.user.is_authenticated:
        return redirect('main:index')
    
    registration_form = UserRegistrationForm()
    # Получаем next из GET или POST запроса
    next_url = request.POST.get('next') or request.GET.get('next', '/delivery')
    
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.first_name}!')
            # Перенаправляем на страницу, с которой пришел пользователь, или на delivery
            return redirect(next_url)
        else:
            messages.error(request, 'Неверный логин или пароль.')
    else:
        form = UserLoginForm()
    
    return render(request, 'main/index.html', {
        'login_form': form,
        'registration_form': registration_form,
        'next_url': next_url,
        'show_login_modal': True  # Флаг для автоматического открытия модального окна
    })


@login_required
def logout_view(request):
    """Выход из системы"""
    logout(request)
    messages.success(request, 'Вы успешно вышли из системы.')
    return redirect('main:index')


@login_required(login_url='/')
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
