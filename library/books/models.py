from django.db import models
from accounts.models import user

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


class bookrequest(models.Model):

    request_status=models.CharField(max_length=10,default="pending")
    request_admin_message=models.CharField(max_length=500,default="")
    book=models.ForeignKey(book,on_delete=models.CASCADE)
    user=models.ForeignKey(user,on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True,null=True)
    aproved_at=models.DateTimeField(null=True, blank=True)
    decline_at=models.DateTimeField(null=True, blank=True)





class issuedbook(models.Model):
    book=models.ForeignKey(book,on_delete=models.CASCADE)
    user=models.ForeignKey(user,on_delete=models.CASCADE)
    bookrequest=models.ForeignKey(bookrequest,on_delete=models.CASCADE,null=True)
    issued_at = models.DateTimeField(auto_now_add=True,null=True)
    due_date = models.DateTimeField(null=True, blank=True)
    return_date=models.DateTimeField(null=True, blank=True)

    fine_amount=models.IntegerField(default=0)
    fine_paid=models.BooleanField(default=False)

    status=models.CharField(max_length=10,choices=[("issued","Issued"),("returned","Returned"),("overdue","Overdue")],default="issued")




    


