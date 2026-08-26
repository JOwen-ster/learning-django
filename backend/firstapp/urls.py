from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world, name='hello'),
    path('hello/<str:name>/', views.hello_name, name='hellon'),
    path('reqtest/', views.get_test, name='req'),
    path('greet/', views.Greeting.as_view(), name='greet'),
    path('add/', views.add_user, name='reserve'),
    path('', views.landing, name='home'),
    path('/', views.landing, name='homealt')
]
