from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .forms import MovieForm
from django.contrib.auth.decorators import login_required

@login_required
def add_movie(request):
    if request.method == "POST":
        form = MovieForm(request.POST, request.FILES)
        if form.is_valid():
            movie = form.save(commit=False)
            movie.owner = request.user
            movie.save()
            messages.success(request, "Movie added successfully! 🎉")

            return redirect("list_movies")
    else:
        form = MovieForm()

    return render(request, "movies/add_movie.html", {"form": form})




def list_movies(request):

    movies = Movie.objects.all()

    # Get search parameters
    query = request.GET.get("q")
    category = request.GET.get("cat")

    # Filter by search text
    if query and query.strip() != "":
        movies = movies.filter(title__icontains=query)

    # Filter by category
    if category and category.strip() != "":
        movies = movies.filter(category__iexact=category)

    context = {
        "movies": movies,
        "query": query,
        "category": category,
    }
    return render(request, "movies/list_movie.html", context)


@login_required
def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if movie.owner != request.user:
        return HttpResponse("You are not allowed to edit this movie.")

    form = MovieForm(request.POST or None, request.FILES or None, instance=movie)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("list_movies")

    return render(request, "movies/edit_movie.html", {"form": form})

@login_required
def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    if movie.owner != request.user:
        return HttpResponse("You cannot delete this movie.")

    movie.delete()
    messages.success(request, "Movie deleted successfully! 🗑️")
    return redirect("list_movies")

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, "movies/movie_detail.html", {"movie": movie})
