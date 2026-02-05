# football/views.py
from django.shortcuts import render
from .models import Coach, Team, Player, Tournament


def home(request):
    return render(request, 'football/home.html')


def coach_list(request):
    coaches = Coach.objects.all()
    return render(request, 'football/coach_list.html', {'coaches': coaches})


def team_list(request):
    teams = Team.objects.select_related('coach').all()
    return render(request, 'football/team_list.html', {'teams': teams})


def player_list(request):
    # Убираем 'coach', потому что в модели Player нет такого ForeignKey
    players = Player.objects.select_related('team').all()
    return render(request, 'football/player_list.html', {'players': players})


def tournament_list(request):
    tournaments = Tournament.objects.all()
    return render(request, 'football/tournament_list.html', {'tournaments': tournaments})