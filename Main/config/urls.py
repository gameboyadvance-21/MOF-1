from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('obras/', include('obras.urls')),
    path('usuarios/', include('usuarios.urls')),
    path('', lambda request: redirect('obras/')),
]