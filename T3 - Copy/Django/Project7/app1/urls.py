from django.urls import path

from . import views


urlpatterns=[
    path("studentl/",views.student_list,name="s1"),
    path("studentl/<int:student_id>",views.student_detail,name="s2")
]