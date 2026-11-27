from django.urls import path
from . import views

urlpatterns = [
    path('', views.slot_list, name='slot_list'),
   
]