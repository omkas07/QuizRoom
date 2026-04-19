from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class UserModel(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    bio = models.TextField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)