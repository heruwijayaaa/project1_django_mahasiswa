from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from mahasiswa.views import logout_view

urlpatterns = [
    path('', lambda request: redirect('home')),
    path('admin/', admin.site.urls),
    path('mahasiswa/', include('mahasiswa.urls')),
    path('logout/', logout_view, name='logout'),
]
