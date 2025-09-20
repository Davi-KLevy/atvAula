# CORRETO: Usando uma lista
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('sobre/', views.sobre, name='sobre'),
]