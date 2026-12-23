from django.shortcuts import render

# Create your views here.

def bootstrap(request):
    return render(request,'bootstrap.html')

def boot1(request):
    return render(request,'boot.html')
