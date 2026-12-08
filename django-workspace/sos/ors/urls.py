from django.contrib import admin
from django.urls import path
from . import views
# from .views import sign_in

urlpatterns = [
    path('', views.welcome),
    path('test/', views.test_ors),
    path('welcome/', views.welcome),
    path('signup/', views.sign_up),
    path('signin/', views.sign_in),
    path('logout/', views.user_logout),
    path('testlist/', views.test_list),
    path('list/', views.user_list),
    path('delete/<int:id>/', views.delete_user),
    path('save/', views.user_save),
    path('save/<int:id>/', views.user_save),


]
