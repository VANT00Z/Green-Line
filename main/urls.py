from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('delivery', views.delivery, name='delivery'),
    path('statistics', views.statistics, name='statistics'),
    path('contacts', views.contacts, name='contacts'),
    path('ex-info', views.ex_info, name='ex_info'),
]
