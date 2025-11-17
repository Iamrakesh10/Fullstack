from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    CATEGORY_CHOICES = [
        ("Action", "Action"),
        ("Comedy", "Comedy"),
        ("Drama", "Drama"),
        ("Horror", "Horror"),
        ("Romance", "Romance"),
        ("Sci-Fi", "Sci-Fi"),
        ("Thriller", "Thriller"),
    ]

    title = models.CharField(max_length=200)
    poster = models.ImageField(upload_to='movie_posters/')
    description = models.TextField()
    release_date = models.DateField()
    actors = models.CharField(max_length=300)
    rating = models.FloatField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    trailer_link = models.URLField()

    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
