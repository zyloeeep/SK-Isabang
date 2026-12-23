from django.urls import path

from . import views

urlpatterns = [
    path('', views.announcement_list, name='dashboard_announcements'),
    path('new/', views.announcement_create, name='dashboard_announcement_create'),
]