from django.contrib import admin
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

from django.urls import path
from . import views

urlpatterns = [
    path('',         views.home,    name='home'),
    path('about/',   views.about,   name='about'),
    path('contact/', views.contact, name='contact'),
]
