from django.shortcuts import render, redirect
from django.db.models import Q
from .models import book
from django.contrib import messages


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




