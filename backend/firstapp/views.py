from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

# Create your views here.
def hello_world(request):
    return HttpResponse(f"Hello, World!")

# dynamic route
def hello_name(request, name):
    return HttpResponse(f"Hello, {name}!")

def landing(request):
    return render(request, 'greeting/landing.html')

# or

class Greeting(View):
    def get(self, request):
        return HttpResponse("Good afternoon!")
