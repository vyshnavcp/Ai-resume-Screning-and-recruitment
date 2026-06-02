
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.upload_resume, name='upload_resume'),
    path('dashboard/',views.dashboard, name='dashboard'),
   
]
