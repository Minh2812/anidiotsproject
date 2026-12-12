from django.shortcuts import render

# Create your views here.
username="ducminh"
def home(request):
    return render(request,'blog/home.html',{'username':username})

def register(request):
    return render(request, 'blog/register.html',{'username':username})

def about(request):
    return render(request, 'blog/about.html',{'username':username})

def news(request):
    return render(request, 'blog/news.html',{'username':username})

def newers(request):
    return render(request, 'blog/newers.html',{'username':username})