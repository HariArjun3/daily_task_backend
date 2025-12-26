from fastapi import APIRouter
from services.task_service import TaskService
from models.task_model import Task
router = APIRouter()

@router.get('/tasks')
def get_tasks():
    task_service = TaskService()
    return task_service.all_tasks()

@router.post('/new_task')
def create_task(task: Task, priority_level: int = 1):
    task_service = TaskService()
    return task_service.create_task(task.dict(), priority_level)