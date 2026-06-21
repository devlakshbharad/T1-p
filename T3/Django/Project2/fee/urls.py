from django.urls import path,include
from django.contrib import admin
from fee import views



urlpatterns=[
    path("fees/",views.fees_django)
]