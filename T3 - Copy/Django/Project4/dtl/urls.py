from django.urls import path
from . import views


urlpatterns= [
    path("d/",views.for_demo),
    path("d1/",views.if_demo)
]