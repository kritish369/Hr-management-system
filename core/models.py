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
    ROLE_CHOICES = [("Employee", "Employee"), ("Admin", "Admin")]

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
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)

    # Address
    address = models.TextField(blank=True)
    housing_allowance_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    transport_allowance_percentage = models.DecimalField(max_digits=5, decimal_places=2
,default=0)
    performance_bonus_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    insurance_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    social_security_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)

                                                            

    # Allowances
    
    def housing_allowance(self,housing_allowance_percentage):
        return self.salary * housing_allowance_percentage / 100
    

    def transport_allowance(self,transport_allowance_percentage):
        return self.salary * transport_allowance_percentage / 100
  
    def performance_bonus(self,performance_bonus_percentage):
        return self.salary * performance_bonus_percentage / 100

    # Deductions
   
    def insurance(self,insurance_percentage):
        return self.salary * insurance_percentage / 100


    def social_security(self,social_security_percentage):
        return self.salary * social_security_percentage / 100

    def tax(self,tax_percentage):
        return self.salary * tax_percentage / 100
    

    # Profile Picture
    profile_picture = models.ImageField(upload_to="employees/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    @property
    def monthly_salary(self):
        return self.salary / 12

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
        

class Payroll(models.Model):

    STATUS_CHOICES = [
        ("paid", "Paid"),
        ("pending", "Pending"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="payrolls")

    period = models.CharField(max_length=20)
    payment_date = models.DateField(null=True, blank=True)

    gross_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_deductions = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    net_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("employee", "period")

    def __str__(self):
        return f"{self.employee.first_name} {self.employee.last_name} - {self.period}"
    
    
class Leave(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="leaves")
    start_date = models.DateField()
    end_date = models.DateField()
    total_day = models.IntegerField()
    leave_type = models.CharField(max_length=50)
    reason = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.first_name} {self.employee.last_name} - {self.start_date} to {self.end_date}"\


class Activity(models.Model):
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    