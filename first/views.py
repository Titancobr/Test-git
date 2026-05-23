from django.shortcuts import render,HttpResponse

def basic(request):
    return render(request,'bbg.html')

def base(request):
    peps=[
        {"name":"ahmed","age":45},
        {"name":"x","age":8},
        {"name":"d","age":6},
        {"name":"1","age":4},
        {"name":"v","age":2},
    ]

    return render(request,"people.html",{'people':peps})




# Create your views here.
