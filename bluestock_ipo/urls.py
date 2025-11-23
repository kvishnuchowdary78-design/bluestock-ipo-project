from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

urlpatterns = [
    path('', home, name='home'),  # Serve frontend at root
    path('admin/', admin.site.urls),
    path('api/', include('ipo.urls')),
]