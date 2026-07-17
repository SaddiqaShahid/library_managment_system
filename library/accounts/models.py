from django.db import models

# Create your models here.

class user(models.Model):
    firstname=models.CharField(max_length=200)
    lastname=models.CharField(max_length=200)
    email=models.EmailField(max_length=200,unique=True)
    password=models.CharField(max_length=200)
    role=models.CharField(max_length=50)
    userid=models.CharField(max_length=200,unique=True)


def __str__(self):
    return f"{self.firstname} {self.firstname} {self.role}"