from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.models import User

from django.contrib.auth.decorators import login_required

from .models import Student

def home(request):
    q1=request.GET.get("q1")
    if q1:
        student=Student.objects.filter(C_name__icontains=q1)
    else:

        student=Student.objects.all()

    return render(request,"home.html",{"student":student,"q1":q1})


def details(request,pk):
     student=Student.objects.all(pk=pk)
     return render(request,"details.html",{"student":student})
    


def add_s(request):
    if request.method=="POST":

        Student.objects.create(
            C_name=request.POST["name"],
            C_code=request.POST["code"],
            Desc=request.POST["desc"],
            Inst=request.POST["inst"],
            duration=request.POST["dur"],
            Credits=request.POST["credits"])
        
        return redirect("home")

    
    return render(request,"add_s.html")

def update_s(request,pk):
    student=get_object_or_404(Student,pk=pk)

    if request.method=="POST":
        student.C_name=request.POST["name"]
        student.C_code=request.POST["code"]
        student.Desc=request.POST["desc"]
        student.Inst=request.POST["inst"]
        student.duration=request.POST["dur"]
        student.Credits=request.POST["credits"]
        student.save()
        return redirect("home")
    return render(request,"update_s.html",{"student":student})


def delete_s(request,pk):
    student=get_object_or_404(Student,pk=pk)
   
    student.delete()
    return redirect('home')
  

   

def login_p(request):
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
              username=form.cleaned_data.get("username")
              password=form.cleaned_data.get("password")
              user=authenticate(request,username=username,password=password)



              if user:
                          
                          login(request,user)
                          return redirect('home')
            

      
     
    form=AuthenticationForm()

    return render(request,"login.html",{"form":form})
def sign_p(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)

        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('home')
    form=UserCreationForm()
    return render(request,"signup.html",{"form":form})

def logout_p(request):
    logout(request)
    return redirect('login')





# Create your views here.


