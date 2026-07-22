from django.shortcuts import render, redirect
from django.db.models import Q
from .models import book, issuedbook
from .models import bookrequest
from django.contrib import messages
from accounts.models import user 
from django.utils import timezone


def book_catalog(request):
    tb = book.objects.all()

    role = request.session.get("role")
    if role == "teacher":
        back_url = "teacher_dashboard"
    elif role == "admin":
        back_url = "admin_dashboard"
    else:
        back_url = "student_dashboard"

    return render(request, "book_catalog.html", {"tb": tb, "back_url": back_url})




def book_create(request):
    if request.method == "POST":

            title=(request.POST.get("title") or "").strip()
            author=(request.POST.get("author") or "").strip()
            quantity=request.POST.get("quantity") or ""
            publisher=(request.POST.get("publisher") or "").strip()
            Edition=(request.POST.get("edition") or "").strip()
            Language=(request.POST.get("language") or "").strip()
            Category=(request.POST.get("Category") or "").strip()
            isbn=request.POST.get("isbn") or ""

            book.objects.create(
                title=title,
                author=author,
                quantity=quantity,
                publisher=publisher,
                Edition=Edition,
                Language=Language,
                Category=Category,
                isbn=isbn,
                availability=False,
                 )

            messages.success(request, f' Book ({tb.title}) added to library!')
            return redirect("book_create")

        
    tb=book.objects.all()
    back_url = "admin_dashboard"     
    return render(request, "manage_books.html", {"tb":tb , "back_url": back_url})







def book_edit(request, book_id):
    edit_book = book.objects.get(id=book_id)

    if request.method == "POST":
        edit_book.title = request.POST.get("title")
        edit_book.author = request.POST.get("author") 
        edit_book.quantity = request.POST.get("quantity") 
        edit_book.publisher = request.POST.get("publisher")
        edit_book.Edition = request.POST.get("Edition") 
        edit_book.Language = request.POST.get("Language") 
        edit_book.Category =request.POST.get("Category")
        edit_book.isbn = request.POST.get("isbn")

        edit_book.save()
        messages.success(request, f' Book ({edit_book.title}) edited and saved in library!')
        return redirect("book_create")

    tb = book.objects.all()
    back_url = "admin_dashboard"
    return render( request,"manage_books.html",{"tb": tb, "edit_book": edit_book, "back_url": back_url})




            

def book_delete(request,book_id):
    selected_book = book.objects.get(id=book_id)
    
    if request.method == "POST":
       selected_book.delete()
       messages.success(request,f'Book ({selected_book.title}) deleted from library!')
       return redirect("book_create")

       


def book_availability(request, book_id):

    selected_book = book.objects.get(id=book_id)

    if request.method == "POST":
        selected_book.availability = not selected_book.availability
        selected_book.save()
        status = "available" if selected_book.availability else "not available"
        messages.success(request, f' Book ({selected_book.title})  marked as {status}.')
        return redirect("book_create")








def book_search(request):
    search = request.GET.get("search", "").strip()
    availability=request.GET.get("availability","")

    books=book.objects.all()

    if search:
        books = books.filter( Q(title__icontains=search) | Q(author__icontains=search) | Q(isbn__icontains=search)
        | Q(Language__icontains=search) | Q(Category__icontains=search) |Q(publisher__icontains=search))



    if availability== "available":
        books=books.filter(availability=True)
    elif availability== "unavailable":
        books=books.filter(availability=False)



    role = request.session.get("role")

    if role == "teacher":
        back_url = "teacher_dashboard"
    elif role == "admin":
        back_url = "admin_dashboard"
    else:
        back_url = "student_dashboard"

    return render(request,"book_catalog.html",{"tb": books,"availability":availability, "search": search, "back_url": back_url})






















def request_book_catalog(request):
    search = request.GET.get("search", "").strip()
    availability=request.GET.get("availability","")

    logged_in_user = user.objects.get(id=request.session["user_id"])
    my_requests = bookrequest.objects.filter(user=logged_in_user)

    books=book.objects.all()

    if search:
        books = books.filter( Q(title__icontains=search) | Q(author__icontains=search) | Q(isbn__icontains=search)
        | Q(Language__icontains=search) | Q(Category__icontains=search) |Q(publisher__icontains=search))



    if availability== "available":
        books=books.filter(availability=True)
    elif availability== "unavailable":
        books=books.filter(availability=False)



    role = request.session.get("role")

    if role == "teacher":
        back_url = "teacher_dashboard"
    else:
        back_url = "student_dashboard"

    return render(request,"request_books.html",{"tb": books,"availability":availability, "search": search, "back_url": back_url, "my_requests": my_requests})


def return_books_page(request):
    """Student / teacher return page — same data source as request catalog."""
    logged_in_user = user.objects.get(id=request.session["user_id"])
    my_requests = bookrequest.objects.filter(user=logged_in_user)
    role = request.session.get("role")
    back_url = "teacher_dashboard" if role == "teacher" else "student_dashboard"
    return render(request, "return_books.html", {"my_requests": my_requests, "back_url": back_url})


    



def submit_book_request(request, book_id):

    selected_book = book.objects.get(id=book_id)
    logged_in_user= user.objects.get(id=request.session["user_id"])

    bookrequest.objects.create( book=selected_book , user=logged_in_user ,request_status="pending")

    created_at=timezone.now()

    messages.success(request, f"Book: {selected_book.title} request sent!")

    return redirect("request_book_catalog")






def incoming_requests(request):
    
    requested_books = bookrequest.objects.all()
    back_url = "admin_dashboard"
    if request.method == "GET":
       return render(request,"incoming_book_requests.html",{"incoming_requests": requested_books, "back_url": back_url})



def approve_book_request(request,request_id):


    if request.method == "POST":
        req=bookrequest.objects.get(id=request_id)


        req.request_status= "approved"
        aproved_at=timezone.now()

        req.request_admin_message=request.POST.get("request_admin_message","")
        req.save()
        messages.success(request, f'Book : {req.book.title} request is accepted !')


        if req.user.role =="teacher":
            
            due=timezone.now() + timezone.timedelta(minutes=2)

        else:
            due=timezone.now()+ timezone.timedelta(minutes=1)



        issued = issuedbook.objects.create(
                   book=req.book,
                   user=req.user,
                   bookrequest=req,
                   due_date=due,
                status="issued",
                )

        messages.success(request, f' Book ({issued.book.title}) is issued to user : ({issued.user.firstname})!')

        req.book.quantity -=1
        if req.book.quantity== 0:
            req.book.availability=False

        req.book.save()
        req.aproved_at = aproved_at
        req.save()

    return redirect("incoming_requests")





        

def decline_book_request(request,request_id):

    if request.method == "POST":
        req= bookrequest.objects.get(id=request_id)
        req.request_status="decline"
        req.request_admin_message= request.POST.get("request_admin_message","")
        req.save()

        messages.success(request,f' Book : {req.book.title} request is declined ! ')

    return redirect("incoming_requests")










def fine_calculation(ib): # ib= issued book

    returning_day= ib.return_date  or timezone.now()

    if returning_day <= ib.due_date:
        ib.fine_amount=0
        return ib 



 
 #   total_days = returning_day-ib.due_date

  #  if ib.user.role == "student":
 #       ib.fine_amount=total_days *500 
  #  else:
  #      ib.fine_amount=0


    
    total_days = (returning_day-ib.due_date).total_seconds() / 60

    if ib.user.role == "student":
        ib.fine_amount=int(total_days) *500 
    else:
        ib.fine_amount=0

        return ib

    



def return_book(request,issuedbook_id):

    if request.method == "POST":
        ret=issuedbook.objects.get(id=issuedbook_id)

        ret.return_date=timezone.now()
        
        if ret.user.role == "student":
           fine_calculation(ret)

        else:
            ret.fine_amount=0

        

        ret.status="returned"
        

        ret.book.quantity +=1
        ret.book.availability = True

        ret.book.save()
        ret.save()
        

        messages.success(request,f' Book : {ret.book.title} is returned by user : {ret.user.firstname}   ! ')

        role = request.session.get("role")


        if role == "admin":
           return redirect("incoming_requests")
        else:
           return redirect("return_books")



