from app.db.mongo import tasks_collection


class TaskService:

    def uuid(self):
        import uuid
        return str(uuid.uuid4())
    
    def all_tasks(self):
        # Logic to retrieve all tasks from the database
        tasks = tasks_collection.find()
        return list(tasks)
    
    def create_task(self, task_data, priority_level):
        # Logic to create a new task in the database
        try:
            task = {
                "id": self.uuid(),
                "title": task_data.get("title"),
                "description": task_data.get("description"),
                "priority": priority_level
            }
            result = tasks_collection.insert_one(task)
            return str(result.inserted_id)

        except Exception as e:
            # Handle exceptions (e.g., log the error)
            return {"error": str(e)}