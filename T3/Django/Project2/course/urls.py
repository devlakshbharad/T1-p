from django.contrib import admin

from django.urls import path,include

from course import views

urlpatterns=[
    path("learnpy/",views.learn_python),
    path("learndj/",views.learn_django)

]