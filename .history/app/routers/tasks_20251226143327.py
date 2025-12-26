from fastapi import APIRouter
from app.services.task_service import TaskService
router = APIRouter()

@router.get('/tasks')
def get_tasks():
    task_service = TaskService()
    return task_service.all_tasks()

@router.post('/new_task')
def create_task(task_data: dict, priority_level: int):
    task_service = TaskService()
    return task_service.create_task(task_data, priority_level)