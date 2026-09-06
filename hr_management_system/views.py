
from urllib import request
from django.db.models import Sum

from django.shortcuts import redirect, render
from core.models import Employee, Department
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login , logout as auth_logout 
from django.contrib import messages
from django.contrib.auth.models import User

print("### views.py LOADED FROM:", __file__) 

#authentication views
def logout_view(request):
    # Log out the user
    auth_logout(request)
    return redirect("login")  # Redirect to the login page after logout
def login_view(request):
    
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)  # log in once here

            if user.is_superuser:
                return redirect("dashboard")

            try:
                if user.employee.role == "Employee":
                    return redirect("my_dashboard")
                else:
                    messages.error(request, "You do not have permission to access this page.")
                    return redirect("login")
            except Employee.DoesNotExist:
                messages.error(request, "No employee profile linked to this account.")
                return redirect("login")

        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "authentication/login.html")
@login_required
def my_dashboard(request):
    emp = Employee.objects.filter(user=request.user).first()
    
    return render(request, "emp_dashboard/my_dashboard.html", {"emp": emp})
@login_required
def leave_request(request):
    return render(request, "emp_dashboard/leave_request.html")
#dashboard
@login_required
def dashboard(request):
    employees = Employee.objects.all()
    no_of_employees = employees.count()
    return render(request, "dashboard/dashboard.html", {"employees": employees, "no_of_employees": no_of_employees})

#employee
@login_required
def employee_list(request):
        
    employees = Employee.objects.all()

    department = request.GET.get("department")
    if department:
        employees = employees.filter(department=department)

    search_query = request.GET.get("q")
    if search_query:
        employees = employees.filter(first_name__icontains=search_query)

    return render(request, "employees/employee_list.html", {"employees": employees})

@login_required
def employee_detail(request,employee_id ):
    employee = Employee.objects.filter(employee_id=employee_id).first()
    return render(request, "employees/employee_detail.html", {"employee": employee})

@login_required
def add_employees(request):
    if request.method == "POST":
        # Process the form data here
        user = User.objects.create_user(
                    username=request.POST.get("employee_id"),
                    password=request.POST.get("password"),)# Redirect to the employee list page after successful submission
        

        Employee.objects.create(
            user = user,
            first_name=request.POST.get("first_name"),
            last_name=request.POST.get("last_name"),
            email=request.POST.get("email"),
            phone_number=request.POST.get("phone_number"),
            gender=request.POST.get("gender"),
            date_of_birth=request.POST.get("date_of_birth") or None,
            employee_id=request.POST.get("employee_id"),
            department=request.POST.get("department"),
            position=request.POST.get("position"),
            joining_date=request.POST.get("joining_date") or None,
            salary=request.POST.get("salary") or 0,
            status=request.POST.get("status"),
            address=request.POST.get("address"),
            profile_picture=request.FILES.get("profile_picture"),
            role =request.POST.get("role")
        )
        
        return redirect("employee_list")  # Redirect to the employee list page after successful submission
        
    return render(request, "employees/add_employees.html")

@login_required
def delete_employee(request, employee_id):
    employee = Employee.objects.filter(id=employee_id).first()
    if employee:
        employee.delete()
    return redirect("employee_list")  # Redirect to the employee list page after deletion
#department
@login_required
def department_list(request):
    departments = Department.objects.all()
    return render(request, "departments/department_list.html", {"departments": departments})

@login_required
def department_detail(request, department_id):
    department = Department.objects.filter(id=department_id).first()
    return render(request, "departments/department_detail.html", {"department": department})

@login_required
def add_department(request):
    if request.method == "POST":
        Department.objects.create(
            name= request.POST.get("department_name"),
            id = request.POST.get("department_id"),
            manager = request.POST.get("department_manager"),
            location = request.POST.get("location"),
            email = request.POST.get("email"),
            phone_extension = request.POST.get("phone_extension"),
            budget = request.POST.get("budget"),
            status = request.POST.get("status"),
            description = request.POST.get("description"),
            department_logo = request.FILES.get("department_logo")
        )
        return redirect("department_list")  # Redirect to the department list page after successful submission
    
    return render(request, "departments/add_department.html")
@login_required
def delete_department(request, department_id):
    department = Department.objects.filter(id=department_id).first()
    if department:
        department.delete()
    return redirect("department_list")  # Redirect to the department list page after deletion
@login_required
def attendance_list(request):
    return render(request, "attendance/attendance_list.html")

@login_required
def attendance_detail(request):
    return render(request, "attendance/attendance_detail.html")
@login_required
def check_in(request):
    return render(request, "attendance/check_in.html")
@login_required
def attendance_report(request):
    return render(request, "attendance/attendance_report.html")
# Leave views
@login_required
def leave_list(request):
    return render(request, "leave/leave_list.html")
@login_required
def leave_detail(request):
    return render(request, "leave/leave_detail.html")
@login_required
def apply_leave(request):
    return render(request, "leave/apply_leave.html")
@login_required
def leave_history(request):
    return render(request, "leave/leave_history.html")
@login_required
def leave_calendar(request):
    return render(request, "leave/leave_calendar.html")
# Payroll views
@login_required
def payroll_list(request):
    return render(request, "payroll/payroll_list.html")
@login_required
def payroll_detail(request):
    return render(request, "payroll/payroll_detail.html")
@login_required
def salary_structure(request):
    return render(request, "payroll/salary_structure.html")
@login_required
def payroll_dashboard(request):
    return render(request, "payroll/payroll_dashboard.html")
@login_required 
def payslip(request):
    return render(request, "payroll/payslip.html")
@login_required
def generate_payroll(request):
    employees = Employee.objects.all()
    count = Employee.objects.count()
    print("### DEBUG count =", count, "employees =", list(employees))
    emp_salary = Employee.objects.aggregate(total_salary=Sum('salary'))['total_salary'] or 0
    monthly_salary = emp_salary / 12
    return render(request, "payroll/generate_payroll.html",{"count": count, "monthly_salary": monthly_salary, "employees": employees})
@login_required
def payroll_history(request):
    return render(request, "payroll/payroll_history.html")
@login_required
def payroll_list(request):
    return render(request, "payroll/payroll_list.html")

# Recruitment views
@login_required
def recruitment_dashboard(request):
    return render(request, "recruitment/recruitment_dashboard.html")
@login_required
def add_applicant(request):
    return render(request, "recruitment/add_applicant.html")
@login_required
def applicant_list(request):
    return render(request, "recruitment/applicant_list.html")
@login_required
def applicant_detail(request):
    return render(request, "recruitment/applicant_detail.html") 
@login_required
def add_job(request):
    return render(request, "recruitment/add_job.html")
@login_required
def job_list(request):
    return render(request, "recruitment/job_list.html")
@login_required
def job_detail(request):
    return render(request, "recruitment/job_detail.html")
@login_required
def recruitment_history(request):
    return render(request, "recruitment/recruitment_history.html")
@login_required
def interview_list(request):
    return render(request, "recruitment/interview_list.html")
@login_required
def schedule_interview(request):
    return render(request, "recruitment/schedule_interview.html")
# Performance views
@login_required
def performance_list(request):
    return render(request, "performance/performance_list.html")
@login_required
def performance_detail(request):
    return render(request, "performance/performance_detail.html")
@login_required
def performance_dashboard(request):
    return render(request, "performance/performance_dashboard.html")
@login_required
def performance_history(request):
    return render(request, "performance/performance_history.html")
@login_required
def add_goal(request):
    return render(request, "performance/add_goal.html")
@login_required
def add_review(request):
    return render(request, "performance/add_review.html")
@login_required
def employee_performance(request):
    return render(request, "performance/employee_performance.html")
@login_required
def feedback(request):
    return render(request, "performance/feedback.html")
@login_required
def goals_list(request):
    return render(request, "performance/goals_list.html")
# Settings view
@login_required
def settings_dashboard(request):
    return render(request, "settings/settings_dashboard.html")
@login_required
def attendance_settings(request):
    return render(request, "settings/attendance_settings.html")
@login_required
def leave_settings(request):
    return render(request, "settings/leave_settings.html")
@login_required
def payroll_settings(request):
    return render(request, "settings/payroll_settings.html")
@login_required
def company_settings(request):
    return render(request, "settings/company_settings.html")
@login_required
def system_preferences(request):
    return render(request, "settings/system_preferences.html")
@login_required
def user_roles(request):
    return render(request, "settings/user_roles.html")
