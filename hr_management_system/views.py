from urllib import request

from django.shortcuts import redirect, render
from core.models import Employee

#dashboard
def dashboard(request):
    employees = Employee.objects.all()
    no_of_employees = employees.count()
    return render(request, "dashboard/dashboard.html", {"employees": employees, "no_of_employees": no_of_employees})

#employee
def employee_list(request):
        
    employees = Employee.objects.all()

    department = request.GET.get("department")
    if department:
        employees = employees.filter(department=department)

    search_query = request.GET.get("q")
    if search_query:
        employees = employees.filter(first_name__icontains=search_query)

    return render(request, "employees/employee_list.html", {"employees": employees})

def employee_detail(request,employee_id ):
    employee = Employee.objects.filter(employee_id=employee_id).first()
    return render(request, "employees/employee_detail.html", {"employee": employee})

def add_employees(request):
    if request.method == "POST":
        # Process the form data here
        
        Employee.objects.create(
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
        )
        return redirect("employee_list")  # Redirect to the employee list page after successful submission
    
    return render(request, "employees/add_employees.html")
#department
def department_list(request):
    return render(request, "departments/department_list.html")
 
def department_detail(request):
    return render(request, "departments/department_detail.html")

def add_department(request):
    return render(request, "departments/add_department.html")
#attendance
def attendance_list(request):
    return render(request, "attendance/attendance_list.html")

def attendance_detail(request):
    return render(request, "attendance/attendance_detail.html")
def check_in(request):
    return render(request, "attendance/check_in.html")
def attendance_report(request):
    return render(request, "attendance/attendance_report.html")
# Leave views
def leave_list(request):
    return render(request, "leave/leave_list.html")
def leave_detail(request):
    return render(request, "leave/leave_detail.html")
def apply_leave(request):
    return render(request, "leave/apply_leave.html")
def leave_history(request):
    return render(request, "leave/leave_history.html")
def leave_calendar(request):
    return render(request, "leave/leave_calendar.html")
# Payroll views
def payroll_list(request):
    return render(request, "payroll/payroll_list.html")
def payroll_detail(request):
    return render(request, "payroll/payroll_detail.html")
def salary_structure(request):
    return render(request, "payroll/salary_structure.html")
def payroll_dashboard(request):
    return render(request, "payroll/payroll_dashboard.html")
def payslip(request):
    return render(request, "payroll/payslip.html")
def generate_payroll(request):
    return render(request, "payroll/generate_payroll.html")
def payroll_history(request):
    return render(request, "payroll/payroll_history.html")
# Recruitment views
def recruitment_dashboard(request):
    return render(request, "recruitment/recruitment_dashboard.html")
def add_applicant(request):
    return render(request, "recruitment/add_applicant.html")
def applicant_list(request):
    return render(request, "recruitment/applicant_list.html")
def applicant_detail(request):
    return render(request, "recruitment/applicant_detail.html") 
def add_job(request):
    return render(request, "recruitment/add_job.html")
def job_list(request):
    return render(request, "recruitment/job_list.html")
def job_detail(request):
    return render(request, "recruitment/job_detail.html")
def recruitment_history(request):
    return render(request, "recruitment/recruitment_history.html")
def interview_list(request):
    return render(request, "recruitment/interview_list.html")
def schedule_interview(request):
    return render(request, "recruitment/schedule_interview.html")
# Performance views
def performance_list(request):
    return render(request, "performance/performance_list.html")
def performance_detail(request):
    return render(request, "performance/performance_detail.html")
def performance_dashboard(request):
    return render(request, "performance/performance_dashboard.html")
def performance_history(request):
    return render(request, "performance/performance_history.html")
def add_goal(request):
    return render(request, "performance/add_goal.html")
def add_review(request):
    return render(request, "performance/add_review.html")
def employee_performance(request):
    return render(request, "performance/employee_performance.html")
def feedback(request):
    return render(request, "performance/feedback.html")
def goals_list(request):
    return render(request, "performance/goals_list.html")
# Settings view
def settings_dashboard(request):
    return render(request, "settings/settings_dashboard.html")
def attendance_settings(request):
    return render(request, "settings/attendance_settings.html")
def leave_settings(request):
    return render(request, "settings/leave_settings.html")
def payroll_settings(request):
    return render(request, "settings/payroll_settings.html")
def company_settings(request):
    return render(request, "settings/company_settings.html")
def system_preferences(request):
    return render(request, "settings/system_preferences.html")
def user_roles(request):
    return render(request, "settings/user_roles.html")
