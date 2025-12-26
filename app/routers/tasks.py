from fastapi import APIRouter, HTTPException, status
from services.task_service import TaskService
from models.task_model import Task
router = APIRouter()

@router.get('/tasks')
def get_tasks():
    """Get all tasks"""
    task_service = TaskService()
    result = task_service.all_tasks()
    if "error" in result:
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    return result

@router.post('/new_task', status_code=201)
def create_task(task: Task):
    """Create a new task"""
    task_service = TaskService()
    result = task_service.create_task(task)
    if "error" in result:
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    return result

@router.get('/get_task/{task_id}')
def get_task(task_id: str):
    """Get a specific task by ID"""
    if not task_id or task_id.strip() == "":
        raise HTTPException(status_code=400, detail="Task ID cannot be empty")
    task_service = TaskService()
    result = task_service.get_task(task_id)
    if "error" in result:
        if "not found" in result["error"].lower():
            raise HTTPException(status_code=404, detail=result["error"])
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    return result

@router.put('/update_task/{task_id}')
def update_task(task_id: str, task: Task):
    """Mark a task as complete or update task details"""
    if not task_id or task_id.strip() == "":
        raise HTTPException(status_code=400, detail="Task ID cannot be empty")
    task_service = TaskService()
    result = task_service.update_task(task_id, task)
    if "error" in result:
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    if not result.get("success"):
        raise HTTPException(status_code=404, detail=result.get("message", "Task not found"))
    return result

@router.delete('/delete_task/{task_id}')
def delete_task(task_id: str):
    """Delete a task by ID"""
    if not task_id or task_id.strip() == "":
        raise HTTPException(status_code=400, detail="Task ID cannot be empty")
    task_service = TaskService()
    result = task_service.delete_task(task_id)
    if "error" in result:
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    if not result.get("success"):
        raise HTTPException(status_code=404, detail=result.get("message", "Task not found"))
    return result

@router.get('/today_tasks')
def get_today_tasks():
    """Get all tasks created today"""
    task_service = TaskService()
    result = task_service.get_today_tasks()
    if "error" in result:
        raise HTTPException(status_code=503, detail=f"Database error: {result['error']}")
    return result

@router.get("/health")
def health_check():
    """Check database connectivity"""
    task_service = TaskService()
    is_healthy = task_service.check_db_connection()
    if not is_healthy:
        raise HTTPException(status_code=503, detail="Database is down")
    return {"status": "healthy"}

@router.get("/")
def root():
    return {"message": "Welcome to the Daily Task Backend API"}
