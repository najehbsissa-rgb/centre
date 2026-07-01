from django.db import models
class Matiere(models.Model):
    NomM=models.CharField(max_length=200)
    description=models.CharField(max_length=200)
    Nombreherures=models.IntegerField()
    def __str__(self):
        return self.NomM

# Create your models here.
