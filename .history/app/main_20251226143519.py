from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import tasks
import uvicorn


app = FastAPI(
    title="Daily Task Backend",
    description="Backend API for managing daily tasks",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

#include router
app.include_router(tasks.router, tags=["All Tasks"])
app.include_router(tasks.router, tags=["Create New Task"])

if __name__ == "__main__":
   uvicorn.run(app, host="0.0.0.0", port=9000)