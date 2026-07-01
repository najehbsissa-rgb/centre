from django.db import models
from django.contrib.auth.models import AbstractBaseUser
class Client(AbstractBaseUser):
    identifier = models.CharField(max_length=40, unique=True)
    age=models.IntegerField()
    Firstname=models.CharField(max_length=200)
    
    USERNAME_FIELD = "identifier"
# Create your models here.
