from django.db import models

# Create your models here.
class book(models.Model):
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=200)
    quantity=models.IntegerField(default=0)
    publisher=models.CharField(max_length=200)
    Edition=models.CharField(max_length=200)
    Language=models.CharField(max_length=200)
    Category=models.CharField(max_length=200)
    isbn=models.CharField(max_length=20,unique=True,default='0000000000000')
    availability=models.BooleanField(default=False)


