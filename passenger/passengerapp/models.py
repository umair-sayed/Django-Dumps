from django.db import models

class Passenger(models.Model):
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    email=models.EmailField()
    rewardpoints=models.IntegerField()


    
# Create your models here.
