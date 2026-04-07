from django.db import models

# Create your models here.
class user(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    contact=models.CharField(max_length=15)
    Password=models.CharField(max_length=100)
    CPassword=models.CharField(max_length=100)
