from django.shortcuts import render

def mainhome(request):
    return render(request,'mainhome.html')