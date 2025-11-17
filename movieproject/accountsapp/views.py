from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from .models import UserProfile
from django.contrib import auth , messages

from moviesapp.models import Movie


def Register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('password1')

        if password == cpassword:

            if User.objects.filter(username=username).exists():
                messages.info(request, "Username already exists!")
                return redirect('register')

            elif User.objects.filter(email=email).exists():
                messages.info(request, "Email already exists!")
                return redirect('register')

            else:
                user = User.objects.create_user(username=username, first_name=firstname, last_name=lastname,
                                                email=email, password=password)
                user.save()

            return redirect('login')

        else:
            messages.info(request, " This Passwords not match!")
            return redirect('register')



    return render(request, 'user/register.html')



def Login(request):
    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('homepage')
        else:
            messages.info(request, "Username or Password is incorrect please provide correct details")
            return redirect('login')

    return render(request, 'user/login.html')

@login_required(login_url='login')
def HomePage(request):
    return render(request, 'user/homepage.html')

def Logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def my_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(request, 'user/my_profile.html', {"profile": profile})

@login_required
def EditProfile(request):
    profile = UserProfile.objects.get(user=request.user)

    if request.method == "POST":
        request.user.first_name = request.POST.get("first_name")
        request.user.last_name = request.POST.get("last_name")
        request.user.email = request.POST.get("email")
        request.user.save()

        profile.mobile = request.POST.get("mobile")
        profile.age = request.POST.get("age")
        profile.gender = request.POST.get("gender")
        profile.save()

        return redirect('myprofile')

    return render(request, 'user/edit_profile.html', {"profile": profile})




@login_required(login_url='login')
def HomePage(request):
    movies = Movie.objects.all()

    search = request.GET.get("q")
    if search:
        movies = movies.filter(title__icontains=search)

    # --- FILTER BY CATEGORY ---
    category = request.GET.get("cat")
    if category and category != "all":
        movies = movies.filter(category=category)

    context = {
        "movies": movies,
        "categories": ["Action", "Drama", "Comedy", "Horror", "Romance", "Sci-Fi", "Thriller"],
    }
    return render(request, "user/homepage.html", context)


