from fastapi import APIRouter
from services.task_service import TaskService
from models.task_model import Task
router = APIRouter()

@router.get('/tasks')
def get_tasks():
    task_service = TaskService()
    return task_service.all_tasks()

@router.post('/new_task')
def create_task(task: Task):
    task_service = TaskService()
    return task_service.create_task(task)

@router.get('/get_task/{task_id}')
def get_task(task_id: str):
    task_service = TaskService()
    return task_service.get_task(task_id)

@router.put('/update_task/{task_id}')
def update_task(task_id: str, task: Task):
    task_service = TaskService()
    return task_service.update_task(task_id, task)

@router.delete('/delete_task/{task_id}')
def delete_task(task_id: str):
    task_service = TaskService()
    return task_service.delete_task(task_id)

@router.get('/today_tasks')
def get_today_tasks():
    task_service = TaskService()
    return task_service.get_today_tasks()

@router.get("/health")
def health_check():
    return {"status": "healthy"}

@router.get("/")
def root():
    return {"message": "Welcome to the Daily Task Backend API"}
