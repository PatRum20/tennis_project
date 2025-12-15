from django.db import models

class Tournament(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()

    def __str__(self):
        return self.name

class Match(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    player1 = models.CharField(max_length=100)
    player2 = models.CharField(max_length=100)
    result = models.CharField(max_length=50, blank=True)
    winner = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.player1} vs {self.player2}"
