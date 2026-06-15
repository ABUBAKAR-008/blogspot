from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('create/', views.create_blog, name='createblog'),
    path('myblogs/', views.myblogs, name='myblogs'),
    path('<int:blog_id>/edit/', views.edit_blog, name='editblog'),
    path('<int:blog_id>/delete/', views.blog_delete, name='deleteblog'), 
    path('register/', views.register, name='register'), 
]

