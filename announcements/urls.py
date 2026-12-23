from django.urls import path

from . import views

urlpatterns = [
    path('', views.announcement_list, name='dashboard_announcements'),
    path('new/', views.announcement_create, name='dashboard_announcement_create'),
    path('<int:pk>/edit/', views.announcement_update, name='dashboard_announcement_edit'),
    path('<int:pk>/delete/', views.announcement_delete, name='dashboard_announcement_delete'),
]