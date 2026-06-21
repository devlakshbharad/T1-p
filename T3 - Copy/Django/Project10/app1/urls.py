from django.urls import path

from . import views


urlpatterns=[
    path("song/",views.t1,name="s1")
]