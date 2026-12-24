from django.urls import path

from . import views

urlpatterns = [
    path('', views.program_list, name='dashboard_programs'),
    path('new/', views.program_create, name='dashboard_program_create'),
    path('<int:pk>/edit/', views.program_update, name='dashboard_program_edit'),
    path('<int:pk>/delete/', views.program_delete, name='dashboard_program_delete'),
]