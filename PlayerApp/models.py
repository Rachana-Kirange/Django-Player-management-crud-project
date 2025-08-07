from django.db import models
class Player(models.Model):
    name = models.CharField(max_length=100)
    jersey_no = models.IntegerField(unique=True)
    runs = models.IntegerField()
    wickets = models.IntegerField()
    team_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.jersey_no}"