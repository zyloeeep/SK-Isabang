from django.contrib import admin
from django.urls import include, path

from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('officials/', views.officials, name='officials'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.dashboard_home, name='dashboard_home'),
    path('dashboard/youth/', views.dashboard_youth, name='dashboard_youth'),
    path('dashboard/announcements/', include('announcements.urls')),
    path('announcements/', include('announcements.public_urls')),
    path('dashboard/programs/', include('programs.urls')),
]