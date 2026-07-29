from django.db import models
from django.contrib.auth.models import AbstractUser
from home.manager import CustomManager
from datetime import datetime

class CustomUser(AbstractUser):
    username = models.CharField(max_length=15, default='Superuser', unique=True)
    name = models.CharField(max_length=20, default=0)
    email = models.EmailField("email_address", unique=True)
    password = models.CharField(max_length=100)
    cpassword = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=datetime.now)
    points = models.IntegerField(default=0) 

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ['username', 'name']
    objects = CustomManager()

    def __str__(self):
        return self.username
