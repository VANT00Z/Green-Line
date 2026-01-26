from django.urls import path, include
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('delivery', views.delivery, name='delivery'),
    path('statistic', views.information, name='information'),
    path('contacts', views.contacts, name='contacts'),
    path('ex-info', views.ex_info, name='ex_info'),
]
