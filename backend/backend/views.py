from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

# Create your views here.
def landing(request):
    return render(request=request, template_name='greeting/landing.html')
