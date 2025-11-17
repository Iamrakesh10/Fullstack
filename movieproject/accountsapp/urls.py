from django.urls import path
from .import views
urlpatterns = [
    path('',views.Register,name='register'),
    path('login/',views.Login,name='login'),
    path('homepage',views.HomePage,name='homepage'),
    path('logout/',views.Logout,name='logout'),
    path('edit-profile/', views.EditProfile, name='editprofile'),
    path('my-profile/', views.my_profile, name='myprofile'),

]
