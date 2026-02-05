from rest_framework import serializers
from .models import Coach, Team, Player, Tournament


class CoachSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coach
        fields = '__all__'


class TeamSerializer(serializers.ModelSerializer):
    coach = CoachSerializer(read_only=True)
    coach_id = serializers.PrimaryKeyRelatedField(
        queryset=Coach.objects.all(),
        source='coach',
        write_only=True
    )

    class Meta:
        model = Team
        fields = '__all__'


class PlayerSerializer(serializers.ModelSerializer):
    team = TeamSerializer(read_only=True)
    team_id = serializers.PrimaryKeyRelatedField(
        queryset=Team.objects.all(),
        source='team',
        write_only=True
    )

    class Meta:
        model = Player
        fields = '__all__'


class TournamentSerializer(serializers.ModelSerializer):
    teams = TeamSerializer(many=True, read_only=True)
    team_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Team.objects.all(),
        source='teams',
        write_only=True
    )

    class Meta:
        model = Tournament
        fields = '__all__'