from django.urls import path
from . import views

urlpatterns = [
    path("book_catalog/", views.book_catalog, name="book_catalog"),
    path("book_search/", views.book_search, name="book_search"),
    path("book_create/",views.book_create,name="book_create"),
    path("book_edit/<int:book_id>/",views.book_edit,name="book_edit"),
    path("book_delete/<int:book_id>/", views.book_delete, name="book_delete"),
    path("book_availability/<int:book_id>/", views.book_availability, name="book_toggle_availability"),
    path("request_book_catalog/", views.request_book_catalog, name="request_book_catalog"),
    path("return_books/", views.return_books_page, name="return_books"),
    path("submit_book_request/<int:book_id>/", views.submit_book_request, name="submit_book_request"),
    path("incoming_requests/",views.incoming_requests,name="incoming_requests"),
    path("approve_book_request/<int:request_id>/", views.approve_book_request, name="approve_book_request"),
    path("decline_book_request/<int:request_id>/", views.decline_book_request, name="decline_book_request"),
    path("return_book/<int:issuedbook_id>/", views.return_book, name="return_book"),

]
