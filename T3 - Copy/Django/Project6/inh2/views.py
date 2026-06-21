from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"inh2/home.html")

def about(request):
    return render(request,"inh2/about.html")