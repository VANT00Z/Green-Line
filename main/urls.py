from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('delivery', views.delivery, name='delivery'),
    path('information', views.information, name='information'),
    path('contacts', views.contacts, name='contacts'),
    path('ex-info', views.ex_info, name='ex_info'),
    path('register', views.register, name='register'),
    path('auth', views.authorization, name='auth'),
    path('delivery', views.makeOrder, name='delivery')
]
