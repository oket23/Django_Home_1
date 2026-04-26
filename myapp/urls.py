from django.urls import path
from . import views

urlpatterns = [
    path('time/', views.current_datetime, name='time'),
    path('table/', views.multiplication_table, name='table'),
    path('programmer/', views.programmers_day, name='programmer'),
]