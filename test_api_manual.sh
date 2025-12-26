#!/bin/bash
# API Testing Examples using cURL
# Run these commands to manually test the API endpoints

echo "=================================="
echo "Django To-Do API Testing Examples"
echo "=================================="
echo ""

# Base URL
BASE_URL="http://127.0.0.1:8000/api"

echo "1. Create a new task (POST)"
echo "----------------------------"
curl -X POST $BASE_URL/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write comprehensive README and API docs",
    "due_date": "2024-12-31",
    "status": "pending"
  }' | jq '.'
echo ""
echo ""

echo "2. Create another task"
echo "----------------------"
curl -X POST $BASE_URL/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Review pull requests",
    "description": "Review and merge pending PRs",
    "status": "in_progress"
  }' | jq '.'
echo ""
echo ""

echo "3. Get all tasks (GET)"
echo "----------------------"
curl -X GET $BASE_URL/tasks/ | jq '.'
echo ""
echo ""

echo "4. Get tasks filtered by status=pending (GET)"
echo "----------------------------------------------"
curl -X GET "$BASE_URL/tasks/?status=pending" | jq '.'
echo ""
echo ""

echo "5. Get specific task by ID (GET)"
echo "--------------------------------"
echo "Note: Replace '1' with actual task ID"
curl -X GET $BASE_URL/tasks/1/ | jq '.'
echo ""
echo ""

echo "6. Update a task (PUT)"
echo "----------------------"
echo "Note: Replace '1' with actual task ID"
curl -X PUT $BASE_URL/tasks/1/update/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated: Complete project documentation",
    "status": "completed"
  }' | jq '.'
echo ""
echo ""

echo "7. Partial update a task (PATCH)"
echo "--------------------------------"
echo "Note: Replace '1' with actual task ID"
curl -X PATCH $BASE_URL/tasks/1/update/ \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress"
  }' | jq '.'
echo ""
echo ""

echo "8. Delete a task (DELETE)"
echo "-------------------------"
echo "Note: Replace '2' with actual task ID"
curl -X DELETE $BASE_URL/tasks/2/delete/ | jq '.'
echo ""
echo ""

echo "9. Test error handling - Create task without title (400)"
echo "---------------------------------------------------------"
curl -X POST $BASE_URL/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Task without title"
  }' | jq '.'
echo ""
echo ""

echo "10. Test error handling - Invalid status (400)"
echo "----------------------------------------------"
curl -X POST $BASE_URL/tasks/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test task",
    "status": "invalid_status"
  }' | jq '.'
echo ""
echo ""

echo "11. Test error handling - Get non-existent task (404)"
echo "-----------------------------------------------------"
curl -X GET $BASE_URL/tasks/99999/ | jq '.'
echo ""
echo ""

echo "12. Test error handling - Update non-existent task (404)"
echo "--------------------------------------------------------"
curl -X PUT $BASE_URL/tasks/99999/update/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "This will fail"
  }' | jq '.'
echo ""
echo ""

echo "=================================="
echo "Testing Complete!"
echo "=================================="
echo ""
echo "Note: Install jq for pretty JSON output: sudo apt install jq"
echo "If jq is not installed, remove '| jq .' from commands"