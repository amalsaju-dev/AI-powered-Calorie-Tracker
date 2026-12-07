from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone = models.CharField(max_length=10,unique=True)

    dob = models.DateField(null = True)
    

    

