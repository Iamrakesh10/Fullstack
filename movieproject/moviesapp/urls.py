from django.urls import path
from .views import add_movie, list_movies, edit_movie, delete_movie , movie_detail

urlpatterns = [
    path("add/", add_movie, name="add_movie"),
    path("all/", list_movies, name="list_movies"),
    path("edit/<int:movie_id>/", edit_movie, name="edit_movie"),
    path("delete/<int:movie_id>/", delete_movie, name="delete_movie"),
path("detail/<int:movie_id>/", movie_detail, name="movie_detail"),
]
