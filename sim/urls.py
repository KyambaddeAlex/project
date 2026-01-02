from django.urls import path
from . import views





urlpatterns = [
    path('', views.home, name='home'),
    path('room/', views.room, name='room'),
    path('change-password/', views.change_password, name='change_password'),
    path('check-balance/', views.check_balance, name='check_balance'),
    path('get-loan/', views.get_loan, name='get_loan'),

]