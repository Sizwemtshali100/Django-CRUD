from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CRUDModel(models.Model):
    TheName = models.CharField(max_length=20)
    TheSurname = models.CharField(max_length=20)

    def __str__(self):
        return self.TheName
        
        
