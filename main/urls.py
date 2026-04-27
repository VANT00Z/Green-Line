from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    # index
    path('', views.index, name='index'),

    # main
    path('delivery', views.delivery, name='delivery'),
    path('information', views.information, name='information'),
    path('contacts', views.contacts, name='contacts'),
    path('ex-info', views.exInfo, name='ex_info'),

    # register n auth
    path('register', views.registration, name='register'),
    path('auth', views.authorization, name='auth'),
    path('check-auth', views.checkAuth, name='check_auth'),

    # cookie
    path('set-cookie', views.setCookie, name='set_cookie'),
    # path('clear-cookie', views.clearCookie, name='clear_cookie'),

    # order
    path('order', views.makeOrder, name='order'),
    # path('check-order', views.checkOrder, name='checkOrder'),

    # other
]
