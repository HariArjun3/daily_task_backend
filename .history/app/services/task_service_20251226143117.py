from app.db.mongo import tasks_collection


class TaskService:
    def all_tasks(self):
        # Logic to retrieve all tasks from the database
        tasks = tasks_collection.find()
        return list(tasks)

        