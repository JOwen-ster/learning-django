from django.shortcuts import render
from django.http import HttpResponse, HttpResponseBadRequest
from django.views import View

# Create your views here.
def hello_world(request):
    return HttpResponse(f"Hello, World!")

# dynamic route
# param name must be the same as the url route
def hello_name(request, name):
    return HttpResponse(f"Hello, {name}!")

def landing(request):
    return render(request, 'greeting/landing.html')

# or

class Greeting(View):
    def get(self, request):
        return HttpResponse("Good afternoon!")

# can also use @require_GET instead of check
def get_test(request):
    if request.method != 'GET':
        return HttpResponseBadRequest('Method must be GET')
    return HttpResponse(f'{request.GET.get('key')}')
