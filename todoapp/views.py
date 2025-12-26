# todoapp/views.py
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
import logging
from .database import TaskDatabase

logger = logging.getLogger('todoapp')

# API Views
@csrf_exempt
@require_http_methods(["POST"])
def create_task_api(request):
    """
    API endpoint to create a new task
    Expected JSON: {"title": "...", "description": "...", "due_date": "YYYY-MM-DD", "status": "..."}
    """
    try:
        data = json.loads(request.body)
        title = data.get('title')
        
        if not title:
            logger.warning("Task creation failed: title is required")
            return JsonResponse({
                'success': False,
                'error': 'Title is required'
            }, status=400)
        
        description = data.get('description', '')
        due_date = data.get('due_date')
        status = data.get('status', 'pending')
        
        # Validate status
        valid_statuses = ['pending', 'in_progress', 'completed']
        if status not in valid_statuses:
            return JsonResponse({
                'success': False,
                'error': f'Status must be one of: {", ".join(valid_statuses)}'
            }, status=400)
        
        task_id = TaskDatabase.create_task(title, description, due_date, status)
        task = TaskDatabase.get_task_by_id(task_id)
        
        logger.info(f"Task created via API: {task_id}")
        return JsonResponse({
            'success': True,
            'message': 'Task created successfully',
            'task': task
        }, status=201)
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON in request body")
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON format'
        }, status=400)
    except Exception as e:
        logger.error(f"Error creating task: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@require_http_methods(["GET"])
def get_tasks_api(request):
    """
    API endpoint to retrieve all tasks or filter by status
    Query parameter: ?status=pending|in_progress|completed
    """
    try:
        status_filter = request.GET.get('status')
        
        if status_filter:
            valid_statuses = ['pending', 'in_progress', 'completed']
            if status_filter not in valid_statuses:
                return JsonResponse({
                    'success': False,
                    'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'
                }, status=400)
        
        tasks = TaskDatabase.get_all_tasks(status_filter)
        logger.info(f"Retrieved {len(tasks)} tasks via API")
        
        return JsonResponse({
            'success': True,
            'count': len(tasks),
            'tasks': tasks
        })
        
    except Exception as e:
        logger.error(f"Error retrieving tasks: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@require_http_methods(["GET"])
def get_task_api(request, task_id):
    """
    API endpoint to retrieve a single task by ID
    """
    try:
        task = TaskDatabase.get_task_by_id(task_id)
        
        if task:
            logger.info(f"Retrieved task {task_id} via API")
            return JsonResponse({
                'success': True,
                'task': task
            })
        else:
            logger.warning(f"Task {task_id} not found")
            return JsonResponse({
                'success': False,
                'error': 'Task not found'
            }, status=404)
            
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["PUT", "PATCH"])
def update_task_api(request, task_id):
    """
    API endpoint to update a task
    Expected JSON: {"title": "...", "description": "...", "due_date": "YYYY-MM-DD", "status": "..."}
    """
    try:
        data = json.loads(request.body)
        
        # Validate status if provided
        if 'status' in data:
            valid_statuses = ['pending', 'in_progress', 'completed']
            if data['status'] not in valid_statuses:
                return JsonResponse({
                    'success': False,
                    'error': f'Status must be one of: {", ".join(valid_statuses)}'
                }, status=400)
        
        success = TaskDatabase.update_task(
            task_id,
            title=data.get('title'),
            description=data.get('description'),
            due_date=data.get('due_date'),
            status=data.get('status')
        )
        
        if success:
            task = TaskDatabase.get_task_by_id(task_id)
            logger.info(f"Task {task_id} updated via API")
            return JsonResponse({
                'success': True,
                'message': 'Task updated successfully',
                'task': task
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'Task not found'
            }, status=404)
            
    except json.JSONDecodeError:
        logger.error("Invalid JSON in request body")
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON format'
        }, status=400)
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_task_api(request, task_id):
    """
    API endpoint to delete a task
    """
    try:
        success = TaskDatabase.delete_task(task_id)
        
        if success:
            logger.info(f"Task {task_id} deleted via API")
            return JsonResponse({
                'success': True,
                'message': 'Task deleted successfully'
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'Task not found'
            }, status=404)
            
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Internal server error'
        }, status=500)


# Template Views
def task_list_view(request):
    """Render the task list page"""
    try:
        status_filter = request.GET.get('status')
        tasks = TaskDatabase.get_all_tasks(status_filter)
        logger.info(f"Rendered task list with {len(tasks)} tasks")
        
        return render(request, 'task_list.html', {
            'tasks': tasks,
            'current_status': status_filter
        })
    except Exception as e:
        logger.error(f"Error rendering task list: {str(e)}")
        return render(request, 'error.html', {
            'error_message': 'Failed to load tasks'
        })


def add_task_view(request):
    """Render the add task page or handle form submission"""
    if request.method == 'POST':
        try:
            title = request.POST.get('title')
            description = request.POST.get('description', '')
            due_date = request.POST.get('due_date') or None
            status = request.POST.get('status', 'pending')
            
            if not title:
                return render(request, 'add_task.html', {
                    'error': 'Title is required'
                })
            
            task_id = TaskDatabase.create_task(title, description, due_date, status)
            logger.info(f"Task {task_id} created via web form")
            return redirect('task_list')
            
        except Exception as e:
            logger.error(f"Error creating task via web form: {str(e)}")
            return render(request, 'add_task.html', {
                'error': 'Failed to create task'
            })
    
    return render(request, 'add_task.html')


def edit_task_view(request, task_id):
    """Render the edit task page or handle form submission"""
    try:
        task = TaskDatabase.get_task_by_id(task_id)
        
        if not task:
            return render(request, 'error.html', {
                'error_message': 'Task not found'
            })
        
        if request.method == 'POST':
            try:
                title = request.POST.get('title')
                description = request.POST.get('description', '')
                due_date = request.POST.get('due_date') or None
                status = request.POST.get('status', 'pending')
                
                if not title:
                    return render(request, 'edit_task.html', {
                        'task': task,
                        'error': 'Title is required'
                    })
                
                success = TaskDatabase.update_task(task_id, title, description, due_date, status)
                
                if success:
                    logger.info(f"Task {task_id} updated via web form")
                    return redirect('task_list')
                else:
                    return render(request, 'edit_task.html', {
                        'task': task,
                        'error': 'Failed to update task'
                    })
                    
            except Exception as e:
                logger.error(f"Error updating task via web form: {str(e)}")
                return render(request, 'edit_task.html', {
                    'task': task,
                    'error': 'Failed to update task'
                })
        
        return render(request, 'edit_task.html', {'task': task})
        
    except Exception as e:
        logger.error(f"Error loading edit task page: {str(e)}")
        return render(request, 'error.html', {
            'error_message': 'Failed to load task'
        })


def view_task_detail(request, task_id):
    """Render the task detail view page"""
    try:
        task = TaskDatabase.get_task_by_id(task_id)
        
        if not task:
            return render(request, 'error.html', {
                'error_message': 'Task not found'
            })
        
        logger.info(f"Viewing task {task_id} details")
        return render(request, 'view_task.html', {'task': task})
        
    except Exception as e:
        logger.error(f"Error loading task detail page: {str(e)}")
        return render(request, 'error.html', {
            'error_message': 'Failed to load task details'
        })