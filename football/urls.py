# football/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('coaches/', views.coach_list, name='coach_list'),
    path('teams/', views.team_list, name='team_list'),
    path('players/', views.player_list, name='player_list'),
    path('tournaments/', views.tournament_list, name='tournament_list'),
]