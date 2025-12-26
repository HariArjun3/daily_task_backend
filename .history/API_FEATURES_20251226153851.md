# Daily Task Backend API - Features & Error Handling

## ✅ Implemented Features

### 1. **Create a Task** ✅
- **Endpoint**: `POST /api/new_task`
- **Request Body**:
```json
{
  "title": "Task name",
  "task_data": "Task description",
  "priority_level": "low|medium|high",
  "created_at": "2025-12-26T10:30:00"  // optional
}
```
- **Response**: `{"success": true, "task_id": "uuid"}`
- **Status Code**: `201 Created`

### 2. **Get All Tasks** ✅
- **Endpoint**: `GET /api/tasks`
- **Response**: Array of all tasks
- **Status Code**: `200 OK` or `503 Service Unavailable` (if DB down)

### 3. **Get Today's Tasks** ✅
- **Endpoint**: `GET /api/today_tasks`
- **Response**: Array of tasks created today
- **Status Code**: `200 OK` or `503 Service Unavailable` (if DB down)

### 4. **Get Specific Task** ✅
- **Endpoint**: `GET /api/get_task/{task_id}`
- **Response**: Task object or error
- **Status Code**: `200 OK`, `404 Not Found`, or `503 Service Unavailable`

### 5. **Mark Task Complete / Update Task** ✅
- **Endpoint**: `PUT /api/update_task/{task_id}`
- **Request Body**: Same as create task
- **Response**: `{"success": true}` or error
- **Status Code**: `200 OK`, `404 Not Found`, or `503 Service Unavailable`

### 6. **Delete a Task** ✅
- **Endpoint**: `DELETE /api/delete_task/{task_id}`
- **Response**: `{"success": true}` or error
- **Status Code**: `200 OK`, `404 Not Found`, or `503 Service Unavailable`

---

## ⚠️ Error Handling

### **What happens if Title is empty?**
- **Status Code**: `422 Unprocessable Entity`
- **Response**:
```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "title"],
      "msg": "ensure this value has at least 1 characters",
      "input": ""
    }
  ]
}
```
- **Reason**: Title field is validated with `min_length=1`

### **What happens if Wrong task_id is sent?**
- **Status Code**: `404 Not Found`
- **Response**:
```json
{
  "detail": "Task not found"
}
```
- **Happens for**: GET, PUT, DELETE operations with non-existent task_id

### **What happens if Empty task_id is sent?**
- **Status Code**: `400 Bad Request`
- **Response**:
```json
{
  "detail": "Task ID cannot be empty"
}
```

### **What happens if DB is down?**
- **Status Code**: `503 Service Unavailable`
- **Response**:
```json
{
  "detail": "Database error: [error message]"
}
```
- **Check DB Status**: Use `GET /api/health` endpoint
  - Returns `{"status": "healthy"}` if connected
  - Returns `503 Service Unavailable` if MongoDB is down

---

## 📊 Example API Calls

### Create a Task
```bash
curl -X POST http://localhost:8000/api/new_task \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy groceries",
    "task_data": "Buy milk, eggs, and bread",
    "priority_level": "high"
  }'
```

### Get Today's Tasks
```bash
curl http://localhost:8000/api/today_tasks
```

### Mark Task Complete
```bash
curl -X PUT http://localhost:8000/api/update_task/{task_id} \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy groceries",
    "task_data": "Buy milk, eggs, and bread",
    "priority_level": "high",
    "completed": true
  }'
```

### Delete a Task
```bash
curl -X DELETE http://localhost:8000/api/delete_task/{task_id}
```

### Check Health
```bash
curl http://localhost:8000/api/health
```
