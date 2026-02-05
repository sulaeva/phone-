from django.contrib import admin
from .models import Coach, Team, Player, Tournament


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age')
    # Убрано 'img', так как ImageField/URL не отображается напрямую в list_display
    # Если очень нужно — см. примечание ниже


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'coach')
    # Поля 'img' и 'logo' (если это ImageField) не отображаются как изображения в списке админки
    # Они покажутся как пути или пусто — лучше убрать из list_display


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'team')


@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'start_date', 'end_date')