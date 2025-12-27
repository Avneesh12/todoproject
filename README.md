# Django To-Do List Application

A comprehensive web application for managing tasks built with Django, featuring RESTful APIs, custom database operations (without ORM), and a beautiful web interface.

## Features

- ✅ **CRUD Operations**: Create, Read, Update, and Delete tasks
- 🌐 **RESTful APIs**: JSON-based API endpoints following REST principles
- 🎨 **Modern UI**: Beautiful, responsive templates for task management
- 🗄️ **Raw SQL**: Custom database operations without Django ORM
- 📝 **Logging**: Comprehensive logging for debugging and monitoring
- ⚠️ **Exception Handling**: Robust error handling throughout the application
- 🧪 **Testing**: Comprehensive test suite with pytest
- 📚 **API Documentation**: Complete API documentation included

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (easily adaptable to PostgreSQL/MySQL)
- **Testing**: pytest, pytest-django
- **Frontend**: HTML5, CSS3, JavaScript

## Project Structure

```
django-todo/
├── todoproject/
│   ├── __init__.py
│   ├── settings.py          # Django settings with logging configuration
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py
├── todoapp/
│   ├── __init__.py
│   ├── models.py            # Task model definition
│   ├── database.py          # Custom database operations (raw SQL)
│   ├── views.py             # API and template views
│   ├── urls.py              # App URL configuration
│   ├── tests/
│   │   └── test_api.py      # Comprehensive API tests
│   └── migrations/
├── templates/
│   ├── base.html            # Base template
│   ├── task_list.html       # Task listing page
│   └── add_task.html        # Add task form
├── logs/
│   └── todo_app.log         # Application logs
├── requirements.txt
├── pytest.ini
├── manage.py
└── README.md
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- virtualenv (recommended)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd django-todo
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**requirements.txt**:
```
Django==4.2.7
pytest==7.4.3
pytest-django==4.7.0
```

### Step 4: Database Setup

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser (optional, for admin access)
python manage.py createsuperuser
```

### Step 5: Create Logs Directory

```bash
mkdir logs
```

### Step 6: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## API Documentation

### Base URL
```
http://127.0.0.1:8000/api/
```

### Authentication
Currently, no authentication is required. Can be easily integrated with Django's authentication system.

---

### 1. Create Task

**Endpoint**: `POST /api/tasks/create/`

**Description**: Creates a new task

**Request Body**:
```json
{
    "title": "Complete project documentation",
    "description": "Write comprehensive README and API docs",
    "due_date": "2024-12-31",
    "status": "pending"
}
```

**Required Fields**:
- `title` (string, max 200 chars)

**Optional Fields**:
- `description` (string)
- `due_date` (string, format: YYYY-MM-DD)
- `status` (string, one of: "pending", "in_progress", "completed")

**Success Response** (201 Created):
```json
{
    "success": true,
    "message": "Task created successfully",
    "task": {
        "id": 1,
        "title": "Complete project documentation",
        "description": "Write comprehensive README and API docs",
        "due_date": "2024-12-31",
        "status": "pending",
        "created_at": "2024-12-26 10:30:00",
        "updated_at": "2024-12-26 10:30:00"
    }
}
```

**Error Response** (400 Bad Request):
```json
{
    "success": false,
    "error": "Title is required"
}
```

---

### 2. Get All Tasks

**Endpoint**: `GET /api/tasks/`

**Description**: Retrieves all tasks or filters by status

**Query Parameters**:
- `status` (optional): Filter by status ("pending", "in_progress", "completed")

**Example Requests**:
```bash
# Get all tasks
GET /api/tasks/

# Get only pending tasks
GET /api/tasks/?status=pending

# Get completed tasks
GET /api/tasks/?status=completed
```

**Success Response** (200 OK):
```json
{
    "success": true,
    "count": 2,
    "tasks": [
        {
            "id": 1,
            "title": "Complete project documentation",
            "description": "Write comprehensive README and API docs",
            "due_date": "2024-12-31",
            "status": "pending",
            "created_at": "2024-12-26 10:30:00",
            "updated_at": "2024-12-26 10:30:00"
        },
        {
            "id": 2,
            "title": "Review code",
            "description": null,
            "due_date": null,
            "status": "completed",
            "created_at": "2024-12-26 09:15:00",
            "updated_at": "2024-12-26 11:20:00"
        }
    ]
}
```

---

### 3. Get Single Task

**Endpoint**: `GET /api/tasks/{task_id}/`

**Description**: Retrieves a specific task by ID

**URL Parameters**:
- `task_id` (integer): The ID of the task

**Example Request**:
```bash
GET /api/tasks/1/
```

**Success Response** (200 OK):
```json
{
    "success": true,
    "task": {
        "id": 1,
        "title": "Complete project documentation",
        "description": "Write comprehensive README and API docs",
        "due_date": "2024-12-31",
        "status": "pending",
        "created_at": "2024-12-26 10:30:00",
        "updated_at": "2024-12-26 10:30:00"
    }
}
```

**Error Response** (404 Not Found):
```json
{
    "success": false,
    "error": "Task not found"
}
```

---

### 4. Update Task

**Endpoint**: `PUT /api/tasks/{task_id}/update/` or `PATCH /api/tasks/{task_id}/update/`

**Description**: Updates an existing task (PUT for full update, PATCH for partial)

**URL Parameters**:
- `task_id` (integer): The ID of the task to update

**Request Body** (all fields optional):
```json
{
    "title": "Updated task title",
    "description": "Updated description",
    "due_date": "2025-01-15",
    "status": "in_progress"
}
```

**Success Response** (200 OK):
```json
{
    "success": true,
    "message": "Task updated successfully",
    "task": {
        "id": 1,
        "title": "Updated task title",
        "description": "Updated description",
        "due_date": "2025-01-15",
        "status": "in_progress",
        "created_at": "2024-12-26 10:30:00",
        "updated_at": "2024-12-26 12:45:00"
    }
}
```

**Error Response** (404 Not Found):
```json
{
    "success": false,
    "error": "Task not found"
}
```

---

### 5. Delete Task

**Endpoint**: `DELETE /api/tasks/{task_id}/delete/`

**Description**: Deletes a task permanently

**URL Parameters**:
- `task_id` (integer): The ID of the task to delete

**Success Response** (200 OK):
```json
{
    "success": true,
    "message": "Task deleted successfully"
}
```

**Error Response** (404 Not Found):
```json
{
    "success": false,
    "error": "Task not found"
}
```

---

## Web Interface

### Task List Page
**URL**: `http://127.0.0.1:8000/`

Features:
- View all tasks in a grid layout
- Filter tasks by status (All, Pending, In Progress, Completed)
- Delete tasks with confirmation
- Beautiful, responsive design

### Add Task Page
**URL**: `http://127.0.0.1:8000/add/`

Features:
- Form to create new tasks
- Input validation
- Required field indicators
- Cancel button to return to task list

## Testing

The project includes comprehensive tests for all API endpoints.

### Running Tests

```bash
# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run specific test file
pytest todoapp/tests/test_api.py

# Run tests with coverage
pytest --cov=todoapp

# Run specific test class
pytest todoapp/tests/test_api.py::TestCreateTaskAPI

# Run specific test method
pytest todoapp/tests/test_api.py::TestCreateTaskAPI::test_create_task_success
```

### Test Coverage

The test suite covers:
- ✅ Task creation with valid and invalid data
- ✅ Retrieving all tasks and filtering by status
- ✅ Retrieving single tasks
- ✅ Updating tasks (full and partial updates)
- ✅ Deleting tasks
- ✅ Error handling for non-existent resources
- ✅ Input validation
- ✅ Database operations

**pytest.ini** configuration:
```ini
[pytest]
DJANGO_SETTINGS_MODULE = todoproject.settings
python_files = tests.py test_*.py *_tests.py
addopts = -v --tb=short
```

## Logging

The application includes comprehensive logging configured in `settings.py`.

### Log Levels
- **INFO**: Successful operations (task creation, updates, deletions)
- **WARNING**: Non-critical issues (task not found, validation errors)
- **ERROR**: Critical errors (database errors, server errors)

### Log Output
Logs are written to:
- **Console**: All log levels (DEBUG and above)
- **File**: `logs/todo_app.log` (INFO and above)

### Example Log Entries
```
INFO 2024-12-26 10:30:15 views Task created successfully with ID: 1
INFO 2024-12-26 10:32:45 views Task 1 updated via API
WARNING 2024-12-26 10:35:20 views Task 999 not found for deletion
ERROR 2024-12-26 10:40:10 database Error creating task: database connection failed
```

## Exception Handling

The application implements robust exception handling:

1. **Database Errors**: All database operations are wrapped in try-except blocks
2. **JSON Parsing**: Invalid JSON requests return proper error responses
3. **Validation Errors**: Input validation with clear error messages
4. **Not Found Errors**: 404 responses for non-existent resources
5. **Server Errors**: 500 responses with generic error messages (details logged)

## Design Decisions

### Why Raw SQL Instead of ORM?
As per requirements, this project uses raw SQL queries instead of Django ORM. The `TaskDatabase` class in `database.py` handles all database operations using `cursor.execute()`.

**Benefits**:
- Full control over SQL queries
- Better understanding of database operations
- Optimized queries for specific use cases
- No ORM overhead

### RESTful API Design
The API follows REST principles:
- Proper HTTP methods (GET, POST, PUT/PATCH, DELETE)
- Resource-based URLs
- JSON request/response format
- Appropriate status codes
- Clear error messages

### Template Integration
Templates use Django's template engine with:
- Template inheritance (base.html)
- AJAX calls to API endpoints for dynamic operations
- Progressive enhancement
- Responsive design

## Deployment Considerations

### Production Checklist

1. **Security**:
   ```python
   DEBUG = False
   SECRET_KEY = os.environ.get('SECRET_KEY')
   ALLOWED_HOSTS = ['your-domain.com']
   ```

2. **Database**:
   - Switch to PostgreSQL or MySQL for production
   - Configure database connection pooling
   - Set up automated backups

3. **Static Files**:
   ```bash
   python manage.py collectstatic
   ```

4. **HTTPS**:
   - Configure SSL certificate
   - Enable SECURE_SSL_REDIRECT

5. **Logging**:
   - Configure log rotation
   - Set up centralized logging (e.g., Sentry)

6. **Authentication**:
   - Add authentication to API endpoints
   - Implement rate limiting

## Future Enhancements

- [ ] User authentication and authorization
- [ ] Task assignment to users
- [ ] Task priorities
- [ ] Task categories/tags
- [ ] Search functionality
- [ ] Task comments
- [ ] Email notifications
- [ ] Task attachments
- [ ] REST API versioning
- [ ] Pagination for large datasets
- [ ] Export tasks (CSV, PDF)
- [ ] Calendar view
- [ ] Dark mode

## Troubleshooting

### Common Issues

**Issue**: Database migration errors
```bash
# Solution: Delete db.sqlite3 and migrations, start fresh
rm db.sqlite3
rm -rf todoapp/migrations/
python manage.py makemigrations todoapp
python manage.py migrate
```

**Issue**: Tests failing
```bash
# Solution: Ensure test database is clean
pytest --create-db
```

**Issue**: Port already in use
```bash
# Solution: Use a different port
python manage.py runserver 8001
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open-source and available under the MIT License.

## Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

---

**Author**: Avneesh Kumar  
**Date**: December 2024  
**Version**: 1.0.0
