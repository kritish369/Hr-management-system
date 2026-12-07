"""
URL configuration for hr_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from hr_management_system import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.dashboard, name="dashboard"),
    #authentication
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    # Employee URLS 
    path("employees/employee_list/", views.employee_list, name="employee_list"),
    path("employees/employee_detail/<str:employee_id>", views.employee_detail, name="employee_detail"),
    path("employees/add_employees/", views.add_employees, name="add_employees"),
    path("employees/delete_employee/<int:employee_id>/", views.delete_employee, name="delete_employee"),
    #Employee dashboard URLS
    path("emp_dashboard/my_dashboard/", views.my_dashboard, name="my_dashboard"),
    path("emp_dashboard/leave_request/<str:employee_id>/", views.leave_request, name="leave_request"),
    # Department URLS
    path("departments/department_list/", views.department_list, name="department_list"),
    path("departments/department_detail/<int:department_id>", views.department_detail, name="department_detail"),
    path("departments/add_department/", views.add_department, name="add_department"),
    path("departments/delete_department/<int:department_id>/", views.delete_department, name="delete_department"),
    # Attendance URLS
    path("attendance/attendance_list/", views.attendance_list, name="attendance_list"),
    path("attendance/attendance_detail/", views.attendance_detail, name="attendance_detail"),
    path("attendance/check_in/", views.check_in, name="check_in"),
    path("attendance/attendance_report/", views.attendance_report, name="attendance_report"),
    # Leave URLS
    path("leave/leave_list/", views.leave_list, name="leave_list"),
    path("leave/leave_detail/<int:id>/", views.leave_detail, name="leave_detail"),
    path("leave/leave_history/", views.leave_history, name="leave_history"),
    path("leave/leave_calendar/", views.leave_calendar, name="leave_calendar"),
    path("leave/update_status/<int:id>/", views.update_leave_status, name="update_leave_status"),
    # Payroll URLS
    path("payroll/payroll_list/", views.payroll_list, name="payroll_list"),
    path("payroll/payroll_detail/", views.payroll_detail, name="payroll_detail"),
    path("payroll/salary_structure/", views.salary_structure, name="salary_structure"),
    path("payroll/payroll_dashboard/", views.payroll_dashboard, name="payroll_dashboard"),
    path("payroll/payslip/", views.payslip, name="payslip"),
    path("payroll/generate_payroll/", views.generate_payroll, name="generate_payroll"),
    path("payroll/payroll_history/", views.payroll_history, name="payroll_history"),
    path("payroll/payroll_list/", views.payroll_list, name="payroll_list"),
    path("payroll/generate_payroll/", views.generate_payroll, name="generate_payroll"),
    
    #Recruitment URLS
    path("recruitment/add_applicant/", views.add_applicant, name="add_applicant"),
    path("recruitment/applicant_list/", views.applicant_list, name="applicant_list"),
    path("recruitment/applicant_detail/", views.applicant_detail, name="applicant_detail"),
    path("recruitment/add_job/", views.add_job, name="add_job"),
    path("recruitment/job_list/", views.job_list, name="job_list"),
    path("recruitment/job_detail/", views.job_detail, name="job_detail"),
    path("recruitment/recruitment_history/", views.recruitment_history, name="recruitment_history"),
    path("recruitment/interview_list/", views.interview_list, name="interview_list"),
    path("recruitment/schedule_interview/", views.schedule_interview, name="schedule_interview"),
    path("recruitment/recruitment_dashboard/", views.recruitment_dashboard, name="recruitment_dashboard"),
    
    # Performance URLS
    path("performance/performance_list/", views.performance_list, name="performance_list"),
    path("performance/performance_detail/", views.performance_detail, name="performance_detail"),
    path("performance/performance_history/", views.performance_history, name="performance_history"),
    path("performance/add_goal/", views.add_goal, name="add_goal"),
    path("performance/add_review/", views.add_review, name="add_review"),
    path("performance/employee_performance/", views.employee_performance, name="employee_performance"),
    path("performance/feedback/", views.feedback, name="feedback"),
    path("performance/goals_list/", views.goals_list, name="goals_list"),
    path("performance/performance_dashboard/", views.performance_dashboard, name="performance_dashboard"),
    # Settings URLS
    path("settings/attendance_settings/", views.attendance_settings, name="attendance_settings"),
    path("settings/leave_settings/", views.leave_settings, name="leave_settings"),
    path("settings/payroll_settings/", views.payroll_settings, name="payroll_settings"),
    path("settings/company_settings/", views.company_settings, name="company_settings"),
    path("settings/system_preferences/", views.system_preferences, name="system_preferences"),
    path("settings/user_roles/", views.user_roles, name="user_roles"),
    path("settings/settings_dashboard/", views.settings_dashboard, name="settings_dashboard"),
    ]