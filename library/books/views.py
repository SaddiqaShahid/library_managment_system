from django.shortcuts import render
from .models import book


def book_catalog(request):
    tb = book.objects.all()
    role = request.session.get("role")
    if role == "teacher":
        back_url = "teacher_dashboard"
    elif role == "admin":
        back_url = "admin_dashboard"
    else:
        back_url = "student_dashboard"

    return render(request, "book_catalog.html", {"tb": tb , "back_url": back_url})





