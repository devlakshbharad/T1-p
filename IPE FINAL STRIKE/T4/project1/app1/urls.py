from django.urls import path,include
from . import views
urlpatterns=[
    path("home/",views.home,name="home"),
    path("login/",views.login_p,name="login"),
    path("signup/",views.sign_p,name="signup"),
    path("logout/",views.logout_p,name="logout"),
    path("details/<int:pk>/",views.details,name="details"),
    path("add/",views.add_s,name="add"),
    path("update/<int:pk>/",views.update_s,name="update"),
    path("delete/<int:pk>/",views.delete_s,name="delete")

]