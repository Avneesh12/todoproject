# todoapp/tests/test_api.py
import pytest
import json
from django.test import Client
from django.urls import reverse
from todoapp.database import TaskDatabase

@pytest.fixture
def client():
    """Create a test client"""
    return Client()

@pytest.fixture
def sample_task_data():
    """Sample task data for testing"""
    return {
        'title': 'Test Task',
        'description': 'This is a test task',
        'due_date': '2024-12-31',
        'status': 'pending'
    }

@pytest.fixture(autouse=True)
def setup_database(django_db_setup, django_db_blocker):
    """Setup test database"""
    with django_db_blocker.unblock():
        # Clean up any existing tasks before each test
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM tasks")

class TestCreateTaskAPI:
    """Test suite for task creation API"""
    
    @pytest.mark.django_db
    def test_create_task_success(self, client, sample_task_data):
        """Test successful task creation"""
        response = client.post(
            reverse('create_task_api'),
            data=json.dumps(sample_task_data),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data['success'] is True
        assert data['message'] == 'Task created successfully'
        assert data['task']['title'] == sample_task_data['title']
        assert data['task']['status'] == sample_task_data['status']
    
    @pytest.mark.django_db
    def test_create_task_missing_title(self, client):
        """Test task creation with missing title"""
        response = client.post(
            reverse('create_task_api'),
            data=json.dumps({'description': 'No title'}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
        assert 'title' in data['error'].lower()
    
    @pytest.mark.django_db
    def test_create_task_invalid_status(self, client):
        """Test task creation with invalid status"""
        response = client.post(
            reverse('create_task_api'),
            data=json.dumps({
                'title': 'Test Task',
                'status': 'invalid_status'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
        assert 'status' in data['error'].lower()
    
    @pytest.mark.django_db
    def test_create_task_invalid_json(self, client):
        """Test task creation with invalid JSON"""
        response = client.post(
            reverse('create_task_api'),
            data='invalid json',
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
        assert 'json' in data['error'].lower()


class TestGetTasksAPI:
    """Test suite for retrieving tasks API"""
    
    @pytest.mark.django_db
    def test_get_all_tasks_empty(self, client):
        """Test retrieving tasks when database is empty"""
        response = client.get(reverse('get_tasks_api'))
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['count'] == 0
        assert data['tasks'] == []
    
    @pytest.mark.django_db
    def test_get_all_tasks_with_data(self, client, sample_task_data):
        """Test retrieving all tasks"""
        # Create test tasks
        TaskDatabase.create_task(**sample_task_data)
        TaskDatabase.create_task(title='Second Task', status='completed')
        
        response = client.get(reverse('get_tasks_api'))
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['count'] == 2
        assert len(data['tasks']) == 2
    
    @pytest.mark.django_db
    def test_get_tasks_filtered_by_status(self, client):
        """Test retrieving tasks filtered by status"""
        # Create tasks with different statuses
        TaskDatabase.create_task(title='Task 1', status='pending')
        TaskDatabase.create_task(title='Task 2', status='pending')
        TaskDatabase.create_task(title='Task 3', status='completed')
        
        response = client.get(reverse('get_tasks_api') + '?status=pending')
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['count'] == 2
        for task in data['tasks']:
            assert task['status'] == 'pending'
    
    @pytest.mark.django_db
    def test_get_tasks_invalid_status_filter(self, client):
        """Test retrieving tasks with invalid status filter"""
        response = client.get(reverse('get_tasks_api') + '?status=invalid')
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False


class TestGetTaskAPI:
    """Test suite for retrieving single task API"""
    
    @pytest.mark.django_db
    def test_get_task_success(self, client, sample_task_data):
        """Test retrieving a specific task"""
        task_id = TaskDatabase.create_task(**sample_task_data)
        
        response = client.get(reverse('get_task_api', args=[task_id]))
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['task']['id'] == task_id
        assert data['task']['title'] == sample_task_data['title']
    
    @pytest.mark.django_db
    def test_get_task_not_found(self, client):
        """Test retrieving non-existent task"""
        response = client.get(reverse('get_task_api', args=[99999]))
        
        assert response.status_code == 404
        data = response.json()
        assert data['success'] is False
        assert 'not found' in data['error'].lower()


class TestUpdateTaskAPI:
    """Test suite for updating task API"""
    
    @pytest.mark.django_db
    def test_update_task_success(self, client, sample_task_data):
        """Test successful task update"""
        task_id = TaskDatabase.create_task(**sample_task_data)
        
        update_data = {
            'title': 'Updated Title',
            'status': 'completed'
        }
        
        response = client.put(
            reverse('update_task_api', args=[task_id]),
            data=json.dumps(update_data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['task']['title'] == update_data['title']
        assert data['task']['status'] == update_data['status']
    
    @pytest.mark.django_db
    def test_update_task_not_found(self, client):
        """Test updating non-existent task"""
        response = client.put(
            reverse('update_task_api', args=[99999]),
            data=json.dumps({'title': 'Updated'}),
            content_type='application/json'
        )
        
        assert response.status_code == 404
        data = response.json()
        assert data['success'] is False
    
    @pytest.mark.django_db
    def test_update_task_invalid_status(self, client, sample_task_data):
        """Test updating task with invalid status"""
        task_id = TaskDatabase.create_task(**sample_task_data)
        
        response = client.put(
            reverse('update_task_api', args=[task_id]),
            data=json.dumps({'status': 'invalid'}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
    
    @pytest.mark.django_db
    def test_update_task_partial(self, client, sample_task_data):
        """Test partial task update (PATCH)"""
        task_id = TaskDatabase.create_task(**sample_task_data)
        original_title = sample_task_data['title']
        
        response = client.patch(
            reverse('update_task_api', args=[task_id]),
            data=json.dumps({'status': 'in_progress'}),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert data['task']['title'] == original_title  # Title unchanged
        assert data['task']['status'] == 'in_progress'  # Status updated


class TestDeleteTaskAPI:
    """Test suite for deleting task API"""
    
    @pytest.mark.django_db
    def test_delete_task_success(self, client, sample_task_data):
        """Test successful task deletion"""
        task_id = TaskDatabase.create_task(**sample_task_data)
        
        response = client.delete(reverse('delete_task_api', args=[task_id]))
        
        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'deleted' in data['message'].lower()
        
        # Verify task is deleted
        task = TaskDatabase.get_task_by_id(task_id)
        assert task is None
    
    @pytest.mark.django_db
    def test_delete_task_not_found(self, client):
        """Test deleting non-existent task"""
        response = client.delete(reverse('delete_task_api', args=[99999]))
        
        assert response.status_code == 404
        data = response.json()
        assert data['success'] is False
        assert 'not found' in data['error'].lower()


class TestDatabaseOperations:
    """Test suite for database operations"""
    
    @pytest.mark.django_db
    def test_task_ordering(self, client):
        """Test that tasks are returned in correct order (newest first)"""
        TaskDatabase.create_task(title='First Task')
        TaskDatabase.create_task(title='Second Task')
        TaskDatabase.create_task(title='Third Task')
        
        tasks = TaskDatabase.get_all_tasks()
        
        assert tasks[0]['title'] == 'Third Task'
        assert tasks[1]['title'] == 'Second Task'
        assert tasks[2]['title'] == 'First Task'