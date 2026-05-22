from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
# Create your models here.
class UserRole(models.Model):
    ROLE_CHOICES = (
        ('user', 'Public User'),
        ('gov', 'Government'),
        ('admin', 'Admin'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return self.user.username
    
class Profile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, null=True, blank=True)

    age = models.IntegerField(null=True, blank=True)
    income = models.FloatField(null=True, blank=True)

    occupation = models.CharField(max_length=50, null=True, blank=True)  # Farmer / Student / Employee / Business

    # Common
    location = models.CharField(max_length=100, null=True, blank=True)
    phone = models.CharField(max_length=15, null=True, blank=True)
    aadhaar = models.CharField(max_length=20, null=True, blank=True)

    # 🔹 Farmer
    land_size = models.FloatField(null=True, blank=True)
    crop_type = models.CharField(max_length=50, null=True, blank=True)

    # 🔹 Student
    education_level = models.CharField(max_length=50, null=True, blank=True)
    institution = models.CharField(max_length=100, null=True, blank=True)

    # 🔹 Employee
    company_name = models.CharField(max_length=100, null=True, blank=True)
    salary = models.FloatField(null=True, blank=True)

    # 🔹 Business
    business_name = models.CharField(max_length=100, null=True, blank=True)
    business_type = models.CharField(max_length=100, null=True, blank=True)
    


    def __str__(self):
        return self.user.username
    
class Scheme(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField()

    min_age = models.IntegerField()
    max_income = models.IntegerField()

    category = models.CharField(max_length=100)

    min_land_size = models.FloatField(null=True, blank=True)
    education_level = models.CharField(max_length=100, null=True, blank=True)
    min_salary = models.IntegerField(null=True, blank=True)
    business_type = models.CharField(max_length=100, null=True, blank=True)

    # NEW FIELDS
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
    

class Application(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    scheme = models.ForeignKey(Scheme, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default="Pending")
    income_certificate = models.FileField(upload_to='certificates/', null=True, blank=True)
    applied_date = models.DateTimeField(auto_now_add=True)
    

class Complaint(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    reply = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.subject