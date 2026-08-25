"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path('admin/', admin.site.urls),
    # this is how to do root
    # this includes every view that was defined in firstapp views.py and connected in urls.py
    # remeber to add the app to settings.py under INSTALLED_APPS
    path('', include("firstapp.urls")),
    # can also do path("app/", ...)" -> localhost/app/hello, localhost/app/greet
    
    path('api/', include('api.urls'))
]
