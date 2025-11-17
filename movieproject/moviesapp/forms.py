from .models import Movie
from django import forms

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = [
            "title",
            "poster",
            "description",
            "release_date",
            "actors",
            "rating",           # <-- ADD THIS
            "category",
            "trailer_link",
        ]
