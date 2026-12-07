
from urllib import request
from django.db.models import Sum
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render , get_object_or_404
from core.models import Employee, Department , Payroll , Leave ,Activity
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login , logout as auth_logout 
from django.contrib import messages
from django.contrib.auth.models import User
from datetime import datetime ,timedelta

print("### views.py LOADED FROM:", __file__) 
print(Employee.objects.all())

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
def leave_request(request,employee_id):
    employee = Employee.objects.filter(employee_id=employee_id).first()
    Activity.objects.create(message=f"{employee.first_name} {employee.last_name} has requested leave.", created_at=datetime.now())
    
    return render(request, "emp_dashboard/leave_request.html",{"employee":employee})
#dashboard
@login_required
def dashboard(request):
    employees = Employee.objects.all()
    no_of_employees = employees.count()
    no_of_departments = Department.objects.count()
    user = request.user
    no_of_leave_requests = Leave.objects.count()
    first_five_activities = Activity.objects.order_by("-created_at")[:5]
    return render(request, "dashboard/dashboard.html", {"employees": employees, "no_of_employees": no_of_employees, "user": user, "no_of_departments": no_of_departments,"no_of_leave_requests":no_of_leave_requests, "first_five_activities": first_five_activities})
#employee
@login_required
def employee_list(request):
    departments = Department.objects.all()
        
    employees = Employee.objects.all()

    department = request.GET.get("department")
    if department:
        employees = employees.filter(department=department)

    search_query = request.GET.get("q")
    if search_query:
        employees = employees.filter(first_name__icontains=search_query)

    return render(request, "employees/employee_list.html", {"employees": employees,"departments":departments})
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
        Activity.objects.create(message=f"{request.POST.get('first_name')} {request.POST.get('last_name')} has been added as a new employee.", created_at=datetime.now())
        
        return redirect("employee_list")  # Redirect to the employee list page after successful submission
    
    departments = Department.objects.all()
        
    return render(request, "employees/add_employees.html",{"departments": departments})

@login_required
def delete_employee(request, employee_id):
    employee = Employee.objects.filter(id=employee_id).first()
    if employee:
        employee.delete()
        
    Activity.objects.create(message=f"{employee.first_name} {employee.last_name} has been removed from the employee list.", created_at=datetime.now())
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
        Activity.objects.create(message=f"{request.POST.get('department_name')} department has been added.", created_at=datetime.now())
        return redirect("department_list")  # Redirect to the department list page after successful submission
    
    return render(request, "departments/add_department.html")
@login_required
def delete_department(request, department_id):
    department = Department.objects.filter(id=department_id).first()
    if department:
        department.delete()
    Activity.objects.create(message=f"{department.name} department has been removed.", created_at=datetime.now())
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
    leave_requests = Leave.objects.all()
    statuses = list(Leave.objects.values_list("status", flat=True))
    approved_count = statuses.count("approved")
    rejected_count = statuses.count("rejected")
    pending_count = statuses.count("pending")
    
    
    
    no_of_leave_requests = leave_requests.count()
    return render(request, "leave/leave_list.html", {"leave_requests": leave_requests ,"no_of_leave_requests": no_of_leave_requests,"approved_count":approved_count,"rejected_count":rejected_count,"pending_count":pending_count})
@login_required
def leave_detail(request,id):
    leave = Leave.objects.filter(id=id).first()
    return render(request, "leave/leave_detail.html",{"leave":leave})

@login_required
def update_leave_status(request, id):
    if not request.user.is_superuser:
        raise PermissionDenied

    leave = get_object_or_404(Leave, id=id)

    if request.method == "POST" and leave.status == "pending":
        status = request.POST.get("status")
        if status in ("approved", "rejected"):
            leave.status = status
            leave.save()
            messages.success(request, f"Leave request {status}.")
        Activity.objects.create(message=f"Leave request for {leave.employee.first_name} {leave.employee.last_name} has been {status}.", created_at=datetime.now())

    return redirect("leave_list")
    
    
    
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
    
    departments = Department.objects.all()
    if request.method == "POST":
        housing_allowance_percentage = float(request.POST.get("housing_allowance_percentage", 0))
        transport_allowance_percentage = float(request.POST.get("transport_allowance_percentage", 0))
        performance_bonus_percentage = float(request.POST.get("performance_bonus_percentage", 0))
        tax_percentage = float(request.POST.get("tax_percentage", 0))
        insurance_percentage = float(request.POST.get("insurance_percentage", 0))
        social_security_percentage = float(request.POST.get("social_security_percentage", 0))
        Employee.objects.update(
            housing_allowance_percentage=housing_allowance_percentage,
            transport_allowance_percentage=transport_allowance_percentage,
            performance_bonus_percentage=performance_bonus_percentage,
            tax_percentage=tax_percentage,
            insurance_percentage=insurance_percentage,  
            social_security_percentage=social_security_percentage
            
        )
        return redirect("payroll_dashboard")  # Redirect to the payroll dashboard after successful submission
        

    return render(request, "payroll/salary_structure.html",{"departments":departments})



@login_required
def generate_payroll(request):
    employees = Employee.objects.filter(status="Active")
    
        
    

    if request.method == "POST":

        employee_ids = request.POST.getlist("employee_ids")

        include_basic = bool(request.POST.get("include_basic"))
        include_allowances = bool(request.POST.get("include_allowances"))
        include_bonuses = bool(request.POST.get("include_bonuses"))
        include_deductions = bool(request.POST.get("include_deductions"))

        payroll_month = request.POST.get("payroll_month")
        payment_date = request.POST.get("payment_date")

        employees_paid_count = 0
        total_payroll = 0

        selected_employees = Employee.objects.filter(id__in=employee_ids)

        for employee in selected_employees:

            gross = 0
            if include_basic:
                gross += employee.monthly_salary
            if include_allowances:
                gross += employee.housing_allowance + employee.transport_allowance
            if include_bonuses:
                pass  # no bonus field on Employee yet — nothing to add
            deductions = 0
            if include_deductions:

                deductions += employee.insurance + employee.social_security

            net = gross - deductions

            payroll, created = Payroll.objects.get_or_create(
                employee=employee,
                period=payroll_month,
                defaults={
                    "payment_date": payment_date,
                    "gross_salary": gross,
                    "total_deductions": deductions,
                    "net_salary": net,
                    "status": "paid",
                }
            )

            if created:
                employees_paid_count += 1
                total_payroll += net

        messages.success(
            request,
            f"Payroll generated for {employees_paid_count} employees, totaling £{total_payroll:.2f}."
        )

        return redirect("payroll_dashboard")

    employees = Employee.objects.filter(status="Active")

    return render(request, "payroll/generate_payroll.html", {
        "employees": employees,
        "count": employees.count(),
        

    })


@login_required
def payroll_dashboard(request):

    paid_payrolls = Payroll.objects.filter(status="paid")

    employees_paid_count = paid_payrolls.count()
    total_payroll = paid_payrolls.aggregate(Sum("net_salary"))["net_salary__sum"] or 0
    
    selected_payrolls = Payroll.objects.filter(created_at__gte = datetime.now()-timedelta(days=7)).order_by("-created_at")[:5]
    now = datetime.now()
    current_month = now.strftime("%B %Y")
    
    current_month_payroll = Payroll.objects.filter(period=current_month)
    total_basic_salary = 0
    total_deductions = 0
    total_net_salary = 0 
    for selected_current_month_payroll in current_month_payroll:
        total_basic_salary += selected_current_month_payroll.employee.monthly_salary
        total_deductions += selected_current_month_payroll.total_deductions
        total_net_salary += selected_current_month_payroll.net_salary
       
        
    
    
    
    

    return render(request, "payroll/payroll_dashboard.html", {
        "employees_paid_count": employees_paid_count,
        "total_payroll": total_payroll,
       
        "selected_payrolls": selected_payrolls,
        "current_month": current_month,
        "total_basic_salary":total_basic_salary,
        "total_deductions":total_deductions,
        "total_net_salary":total_net_salary
        
        
        
    })


@login_required 
def payslip(request):
    return render(request, "payroll/payslip.html")

@login_required
def payroll_history(request):
    return render(request, "payroll/payroll_history.html")
@login_required
def payroll_list(request):
    return render(request, "payroll/payroll_list.html", {"payrolls": Payroll.objects.all(),"total_payroll": Payroll.objects.aggregate(Sum("net_salary"))["net_salary__sum"] or 0,"emp_count": Employee.objects.filter(status="Active").count(),"emp_paid_count": Payroll.objects.filter(status="paid").count()})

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
