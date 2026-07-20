from django.urls import path
from . import views

urlpatterns = [
    path("book_catalog/", views.book_catalog, name="book_catalog"),
    path("book_search/", views.book_search, name="book_search"),
    path("book_create/",views.book_create,name="book_create"),
    path("book_edit/<int:book_id>/",views.book_edit,name="book_edit"),
    path("book_delete/<int:book_id>/", views.book_delete, name="book_delete"),
    path("book_availability/<int:book_id>/", views.book_availability, name="book_toggle_availability"),
]
