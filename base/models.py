from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    first_name=models.CharField(blank=False, max_length=50)
    last_name=models.CharField(blank=False, max_length=50)
    email=models.EmailField(blank=False, max_length=254)
    phone_number=models.IntegerField(default=670000000)
    
    def __str__(self) -> str:
        return self.first_name + ' ' + self.last_name
    
    
    @property
    def name_abb(self):
        return self.first_name[0].upper()+self.last_name[0].upper()
    
class Student(models.Model):
    grade=(
        ('Nursery','Nursery'),
        ('Primary 1','Primary 1'),
        ('Primary 2','Primary 2'),
        ('Primary 3','Primary 3'),
        ('Primary 4','Primary 4'),
        ('Primary 5','Primary 5'),
        ('Primary 6','Primary 6')
    )
    first_name=models.CharField(blank=False, max_length=50)
    last_name=models.CharField(blank=False, max_length=50)
    dob=models.DateField(auto_now=False, auto_now_add=False)
    grade_level=models.CharField(choices=grade, max_length=20)
    parent_name=models.CharField(blank=False, max_length=50)
    parent_email=models.CharField(blank=False, max_length=50)
    parent_phone=models.IntegerField(default=670000000)
    address=models.CharField(blank=False, max_length=50)
    
    def __str__(self) -> str:
        return self.first_name + ' ' + self.last_name
    
