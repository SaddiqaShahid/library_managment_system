from django.shortcuts import render
from library.decorator import role_required

@role_required(['student'])
def student_dashboard(request):
    return render(request, "student_dashboard.html")

@role_required(['teacher'])
def teacher_dashboard(request):
    return render(request, "teacher_dashboard.html")

@role_required(['admin'])
def admin_dashboard(request):
    return render(request, "admin_dashboard.html")
