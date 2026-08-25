from django.urls import path
from . import views

urlpatterns = [
    path('hello', views.hello_world),
    path('hello/<str:name>', views.hello_name),
    path('reqtest', views.get_test),
    path('greet', views.Greeting.as_view()),
    path('', views.landing),
]
