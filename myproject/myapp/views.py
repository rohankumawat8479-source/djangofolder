from django.shortcuts import render

# Create your views here.
def sum(request):
    return render(request,'index.html')
