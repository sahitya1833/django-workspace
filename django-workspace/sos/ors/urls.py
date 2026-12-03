from django.contrib import admin
from django.urls import path
from . import views
from .views import sign_in

urlpatterns = [
    path('test3/', views.test_ors),
    path('welcome/', views.welcome),
    path('signup/', views.sign_up),
    path('signin/', views.sign_in),
]
