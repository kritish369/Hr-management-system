from django.db import models
from django.contrib.auth.models import User


class Employee(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    DEPARTMENT_CHOICES = [
        ("IT", "IT"),
        ("HR", "HR"),
        ("Finance", "Finance"),
        ("Marketing", "Marketing"),
    ]

    STATUS_CHOICES = [
        ("Active", "Active"),
        ("Inactive", "Inactive"),
        ("Probation", "Probation"),
    ]
    ROLE_CHOICES = [("Employee","Employee"),("Admin","Admin")]
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    # Personal Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
   
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField(null=True, blank=True)

    # Employment Information
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    position = models.CharField(max_length=100)
    joining_date = models.DateField(null=True, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    role = models.CharField(max_length=50,choices=ROLE_CHOICES)

    # Address
    address = models.TextField(blank=True)

    # Profile Picture
    profile_picture = models.ImageField(upload_to="employees/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        ordering = ["-created_at"]
    
class Department(models.Model):
    name = models.CharField(max_length=100)
    id = models.AutoField(primary_key=True)
    manager = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    email = models.EmailField()
    phone_extension = models.CharField(max_length=10)
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=[("Active", "Active"), ("Inactive", "Inactive")])
    description = models.TextField(blank=True)
    department_logo = models.ImageField(upload_to="departments/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["-created_at"]