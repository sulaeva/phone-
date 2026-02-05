from django.db import models


class Coach(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    img = models.ImageField(upload_to='coach_img')

    def __str__(self):
        return f"{self.name} (ID: {self.id})"


class Team(models.Model):
    name = models.CharField(max_length=50)
    coach = models.OneToOneField(Coach, on_delete=models.CASCADE, related_name='team', null=True, blank=True)
    img = models.ImageField(upload_to='team_img', blank=True, null=True)
    logo = models.ImageField(upload_to='team_logo', blank=True, null=True)

    def __str__(self):
        return f"{self.name} (ID: {self.id})"


class Player(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    img = models.ImageField(upload_to='player_img')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')

    def __str__(self):
        return f"{self.name} (ID: {self.id})"


class Tournament(models.Model):
    name = models.CharField(max_length=100)
    teams = models.ManyToManyField(Team, related_name='tournaments')
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return f"{self.name} (ID: {self.id})"