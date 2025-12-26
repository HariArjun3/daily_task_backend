from db.mongo import tasks_collection
from datetime import datetime


class TaskService:

    def uuid(self):
        import uuid
        return str(uuid.uuid4())
    
    def all_tasks(self):
        # Logic to retrieve all tasks from the database
        try:
            tasks = tasks_collection.find()
            result = []
            for task in tasks:
                task["_id"] = str(task["_id"])  # Convert ObjectId to string
                result.append(task)
            return result
        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}    
        return result
    
    def create_task(self, task):
        # Logic to create a new task in the database
        try:
            flag = False
            task_doc = {
                "id": self.uuid(),
                "title": task.title,
                "task_data": task.task_data,
                "priority_level": task.priority_level,
                "created_at": task.created_at or datetime.now(),
                "description": task.description,
                "completed": task.completed
            }
            result = tasks_collection.insert_one(task_doc)
            if result.inserted_id:
                flag = True
                return {"success": flag, "task_id": task_doc["id"]}
            return {"success": flag}

        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}