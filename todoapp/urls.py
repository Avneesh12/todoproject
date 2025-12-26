# todoapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('api/tasks/', views.get_tasks_api, name='get_tasks_api'),
    path('api/tasks/create/', views.create_task_api, name='create_task_api'),
    path('api/tasks/<int:task_id>/', views.get_task_api, name='get_task_api'),
    path('api/tasks/<int:task_id>/update/', views.update_task_api, name='update_task_api'),
    path('api/tasks/<int:task_id>/delete/', views.delete_task_api, name='delete_task_api'),
    
    # Template views
    path('', views.task_list_view, name='task_list'),
    path('add/', views.add_task_view, name='add_task'),
    path('view/<int:task_id>/', views.view_task_detail, name='view_task'),
    path('edit/<int:task_id>/', views.edit_task_view, name='edit_task'),
]