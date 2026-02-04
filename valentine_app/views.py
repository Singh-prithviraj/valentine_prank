
from django.shortcuts import render

def home(request):
    return render(request, "valentine_app/index.html")

def yes_page(request):
    return render(request, "valentine_app/yes.html")
