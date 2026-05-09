"""
URL configuration for LMS project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from student_crud import views


urlpatterns = [
    path('',views.homepage, name="homepage"),
    # path('home/', views.home, name="HOME"),
    path('student/', views.student, name="STUDENT"),
    path('student/add/', views.add_student, name="ADD STUDENT"),
    path('student/view/', views.view_student, name="VIEW STUDENT"),
    path("details/<int:id>",views.details,name="details"),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]