from django.shortcuts import render, redirect
from .models import user
from django.contrib import messages


def home(request):
    return render(request, "homepage.html")



def signup(request):
    if request.method == "GET":
        return render(request, "signup.html")

    elif request.method == "POST":
        firstname = (request.POST.get("firstname") or "").strip()
        lastname = (request.POST.get("lastname") or "").strip()
        email = (request.POST.get("email") or "").strip().lower()
        password = request.POST.get("password") or ""



        # only ucp emails allowed
        if not email.endswith(("@student.ucp.edu.pk", "@teacher.ucp.edu.pk", "@libraryadmin.ucp.edu.pk")):
            messages.error(request, "Only UCP emails are allowed.")
            return redirect("signup")



        # one email can make one account
        if user.objects.filter(email=email).exists():
            messages.error(request, "email already exists.")
            return redirect("signup")

        if email.endswith("@student.ucp.edu.pk"):
            role = "student"
        elif email.endswith("@teacher.ucp.edu.pk"):
            role = "teacher"
        else:
            role = "admin"

        # create user when all checks pass
        user.objects.create(
            firstname=firstname,
            lastname=lastname,
            email=email,
            password=password,
            role=role,
            userid=email,
        )

        messages.success(request, "Account successfully created!")
        return redirect("login")


def login(request):
    if request.method == "GET":
        return render(request, "login.html")

    elif request.method == "POST":
        email = (request.POST.get("email") or "").strip().lower()
        password = request.POST.get("password")

        # check user exists
        account = user.objects.filter(email__iexact=email).first()

        if account is None:
            messages.error(request, "Invalid email")
            return redirect("login")

            
        if account.password != password:
            messages.error(request, "Invalid password!")
            return redirect("login")
            

        # role redirect by email type
        if email.endswith("@student.ucp.edu.pk"):
            request.session["user_id"]=account.id
            request.session["role"] = "student" 
            request.session["first_name"] = account.firstname
            request.session["last_name"] = account.lastname
            return redirect("student_dashboard")

        if email.endswith("@teacher.ucp.edu.pk"):
            request.session["user_id"]=account.id
            request.session["role"] = "teacher"  
            request.session["first_name"] = account.firstname
            request.session["last_name"] = account.lastname
            return redirect("teacher_dashboard")

        if email.endswith("@libraryadmin.ucp.edu.pk"):
            request.session["user_id"]=account.id
            request.session["role"]="admin"
            request.session["first_name"] = account.firstname
            request.session["last_name"] = account.lastname
            return redirect("admin_dashboard")

        return redirect("login")
