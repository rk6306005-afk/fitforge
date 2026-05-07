from django.db import models
from django.contrib.auth.models import User

class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    exercise = models.CharField(max_length=100)
    sets = models.IntegerField()
    reps = models.IntegerField()
    weight = models.FloatField()
    date = models.DateField(auto_now_add=True)   # NEW
    category = models.CharField(max_length=50)   # NEW

    def __str__(self):
        return self.exercise