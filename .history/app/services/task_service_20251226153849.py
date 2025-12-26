from db.mongo import tasks_collection, client
from datetime import datetime


class TaskService:
    
    def check_db_connection(self):
        """Check if database is connected"""
        try:
            client.server_info()
            return True
        except Exception as e:
            return False

    def uuid(self):
        import uuid
        return str(uuid.uuid4())
    
    def get_today_tasks(self):
        # Logic to retrieve today's tasks from the database
        datetime_today = datetime.now().date()
        try:
            tasks = tasks_collection.find({
                "created_at": {
                    "$gte": datetime.combine(datetime_today, datetime.min.time()),
                    "$lt": datetime.combine(datetime_today, datetime.max.time())
                }
            })
            result = []
            for task in tasks:
                task["_id"] = str(task["_id"])  # Convert ObjectId to string
                result.append(task)
            return result
        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}
    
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
        
    def get_task(self, task_id):
        # Logic to retrieve a specific task by ID from the database
        try:
            task = tasks_collection.find_one({"id": task_id})
            if task:
                task["_id"] = str(task["_id"])  # Convert ObjectId to string
                return task
            return {"error": "Task not found"}
        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}
        
    def update_task(self, task_id, task):
        # Logic to update a specific task by ID in the database
        try:
            if task_id is None:
                return {"error": "Task ID is required"}
            update_data = {
                "title": task.title,
                "task_data": task.task_data,
                "priority_level": task.priority_level,
                "description": task.description,
                "completed": task.completed
            }
            result = tasks_collection.update_one(
                {"id": task_id},
                {"$set": update_data}
            )
            if result.modified_count > 0:
                return {"success": True}
            return {"success": False, "message": "No changes made or task not found"}
        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}

    def delete_task(self, task_id):
        # Logic to delete a specific task by ID from the database
        try:
            result = tasks_collection.delete_one({"id": task_id})
            if result.deleted_count > 0:
                return {"success": True}
            return {"success": False, "message": "Task not found"}
        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}
        

    