# todoapp/database.py
"""
Custom database operations without using Django ORM
"""
from django.db import connection
import logging

logger = logging.getLogger('todoapp')

class TaskDatabase:
    """Handle all database operations for tasks using raw SQL"""
    
    @staticmethod
    def create_task(title, description=None, due_date=None, status='pending'):
        """Create a new task in the database"""
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO tasks (title, description, due_date, status, created_at, updated_at)
                    VALUES (%s, %s, %s, %s, datetime('now'), datetime('now'))
                    """,
                    [title, description, due_date, status]
                )
                task_id = cursor.lastrowid
                logger.info(f"Task created successfully with ID: {task_id}")
                return task_id
        except Exception as e:
            logger.error(f"Error creating task: {str(e)}")
            raise
    
    @staticmethod
    def get_task_by_id(task_id):
        """Retrieve a single task by ID"""
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, description, due_date, status, created_at, updated_at
                    FROM tasks WHERE id = %s
                    """,
                    [task_id]
                )
                row = cursor.fetchone()
                if row:
                    return TaskDatabase._row_to_dict(row)
                return None
        except Exception as e:
            logger.error(f"Error retrieving task {task_id}: {str(e)}")
            raise
    
    @staticmethod
    def get_all_tasks(status_filter=None):
        """Retrieve all tasks, optionally filtered by status"""
        try:
            with connection.cursor() as cursor:
                if status_filter:
                    cursor.execute(
                        """
                        SELECT id, title, description, due_date, status, created_at, updated_at
                        FROM tasks
                        WHERE status = %s
                        ORDER BY created_at DESC, id DESC
                        """,
                        [status_filter]
                    )
                else:
                    cursor.execute(
                        """
                        SELECT id, title, description, due_date, status, created_at, updated_at
                        FROM tasks
                        ORDER BY created_at DESC, id DESC
                        """
                    )

                rows = cursor.fetchall()
                return [TaskDatabase._row_to_dict(row) for row in rows]

        except Exception as e:
            logger.error(f"Error retrieving tasks: {str(e)}")
            raise

    
    @staticmethod
    def update_task(task_id, title=None, description=None, due_date=None, status=None):
        """Update an existing task"""
        try:
            # Build dynamic update query
            update_fields = []
            params = []
            
            if title is not None:
                update_fields.append("title = %s")
                params.append(title)
            if description is not None:
                update_fields.append("description = %s")
                params.append(description)
            if due_date is not None:
                update_fields.append("due_date = %s")
                params.append(due_date)
            if status is not None:
                update_fields.append("status = %s")
                params.append(status)
            
            if not update_fields:
                logger.warning(f"No fields to update for task {task_id}")
                return False
            
            update_fields.append("updated_at = datetime('now')")
            params.append(task_id)
            
            query = f"UPDATE tasks SET {', '.join(update_fields)} WHERE id = %s"
            
            with connection.cursor() as cursor:
                cursor.execute(query, params)
                rows_affected = cursor.rowcount
                
                if rows_affected > 0:
                    logger.info(f"Task {task_id} updated successfully")
                    return True
                else:
                    logger.warning(f"Task {task_id} not found for update")
                    return False
        except Exception as e:
            logger.error(f"Error updating task {task_id}: {str(e)}")
            raise
    
    @staticmethod
    def delete_task(task_id):
        """Delete a task from the database"""
        try:
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM tasks WHERE id = %s", [task_id])
                rows_affected = cursor.rowcount
                
                if rows_affected > 0:
                    logger.info(f"Task {task_id} deleted successfully")
                    return True
                else:
                    logger.warning(f"Task {task_id} not found for deletion")
                    return False
        except Exception as e:
            logger.error(f"Error deleting task {task_id}: {str(e)}")
            raise
    
    @staticmethod
    def _row_to_dict(row):
        """Convert database row to dictionary"""
        return {
            'id': row[0],
            'title': row[1],
            'description': row[2],
            'due_date': row[3],
            'status': row[4],
            'created_at': row[5],
            'updated_at': row[6]
        }