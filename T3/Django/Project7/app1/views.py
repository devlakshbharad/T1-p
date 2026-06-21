from django.shortcuts import render,get_object_or_404
from app1.models import Student


def student_list(request):

    query=request.GET.get("q")

    if query:
        data=Student.objects.filter(name__icontains=query)
    else:
         
         data=Student.objects.all()




   
    return render(request,"app1/s_list.html",{"data":data})

def student_detail(request,student_id):
    data2=Student.objects.get(pk=student_id)
    #data2=get_object_or_404(Student,pk=student_id)

    return render(request,"app1/s_de.html",{"data2":data2})

    





# Create your views here.
