from django.urls import path

from . import views

urlpatterns = [
    path('', views.public_announcement_list, name='announcements'),
    path('<int:pk>/', views.public_announcement_detail, name='announcement_detail'),
]