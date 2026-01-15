from django.db import models

# Create your models here.

class Post(models.Model):
    name = models.CharField(max_length=255)
    scientificname = models.CharField(max_length=255)
    price=models.IntegerField()
    description=models.TextField()
    image=models.ImageField(upload_to='')