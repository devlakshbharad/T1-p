from django.urls import path
from django.contrib import admind
from result import views


urlpatterns=[
    path("djangores/",views.res_dj)
]