from fastapi import FastAPI

app = FastAPI()

class TaskService:
    def get_all_tasks(self):
        # Logic to retrieve all tasks
        return "Retrieving all tasks"
