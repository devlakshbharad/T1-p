from django.shortcuts import render


from app1.models import Music

def t1(request):
    data=Music.objects.all()

    if request.method=="POST":
        song=request.POST.get("q")
        year=request.POST.get("q1")
        artist=request.POST.get("q2")

        if song:
            data=Music.objects.filter(song__icontains=song)
        if year:
            data=Music.objects.filter(song__icontains=year)
        if artist:
            data=Music.objects.filter(song__icontains=artist)
        




    return render(request,"app1/t.html",{"data":data})
# Create your views here.
