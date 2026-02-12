from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('create/', views.create_post, name='create_post'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('like/<int:id>/', views.like_post, name='like_post'),
    path('edit/<int:id>/', views.edit_post, name='edit_post'),
path('delete/<int:id>/', views.delete_post, name='delete_post'),
]
