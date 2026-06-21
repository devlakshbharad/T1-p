from django.shortcuts import render

def for_demo(request):

    # data=[1,2,3,4,5]
    return render(request,"dtl/for.html",{"data":[1,2,3,4,5]})
def if_demo(request):
    cname="django"
    duration="4months"
    seats=10
    d_details={"nm":cname,"d":duration,"s":seats}


    return render(request,"dtl/if.html",d_details)
# Create your views here.
