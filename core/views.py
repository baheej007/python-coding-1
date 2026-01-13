from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    skills = ['Python', 'Django', 'FastAPI']
    return render(request, 'home.html', {'skills': skills})








    
