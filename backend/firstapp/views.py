from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseBadRequest
from django.views import View
from . import forms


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

def add_user(request):
    if request.method == 'POST':
        # ['first_name', 'last_name', 'guest_count', 'comments']
        form = forms.UserForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    elif request.method == 'GET':
        form = forms.UserForm()

    return render(request, 'add.html', {"form": form})
