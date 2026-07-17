from django.urls import path
from . import views

urlpatterns = [
    path("book_catalog/", views.book_catalog, name="book_catalog"),
]
