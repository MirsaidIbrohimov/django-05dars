from django.http import HttpResponse
from django.shortcuts import render
from .models import  Blog
def hello_world(request):
    return HttpResponse("Hello, World!")
def home(request):
    blogs = Blog.objects.all()
    context = {
        'blogs': blogs
    }
    return render(request, 'blog.html', context)
# Create your views here.
