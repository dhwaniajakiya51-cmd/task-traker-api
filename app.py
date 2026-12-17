
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI(title="Task Tracker API")

tasks = []


class Task(BaseModel):
    task_id: int
    description: str
    status: Literal["pending", "in_progress", "completed"]


class TaskStatus(BaseModel):
    status: Literal["pending", "in_progress", "completed"]


@app.get("/")
def home():
    return {
        "message": "Welcome to Task Tracker API",
        "version": "1.0"
    }


@app.post("/tasks")
def add_task(task: Task):
    for t in tasks:
        if t["task_id"] == task.task_id:
            raise HTTPException(
                status_code=409,
                detail="Task ID already exists"
            )

    tasks.append(task.model_dump())

    return {
        "message": "Task added successfully",
        "task": task
    }


@app.get("/tasks")
def get_tasks(
    status: Optional[Literal[
        "pending", "in_progress", "completed"
    ]] = Query(default=None)
):
    if status:
        return [
            task for task in tasks
            if task["status"] == status
        ]

    return tasks


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["task_id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.patch("/tasks/{task_id}/status")
def update_status(task_id: int, task_status: TaskStatus):
    for task in tasks:
        if task["task_id"] == task_id:
            task["status"] = task_status.status

            return {
                "message": "Task status updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

    
    
    
    
    
        
#     Q1.(a) Create a FastAPI application (without any database) for managing a task tracker . Store the records in an in-memory Python lisy.
#     (i) Define a Pydantic model task with task_id (int) , description (str) , and status (str) . Validate status so that it accepts only "pending,"in_progress",or"completed".
#     (ii) Create POST/tasks to add a task, GET /tasks to list all tasks and GET/tasks /{task_id} to fetch a task . Return HTTP 404 if the task is not found.
#     (b) Extend the same application.
#     (i) Add PATCH/yasks/{task_id}/status to update only the status of an exixting task . Return HTTP 404 if the task does not exist.
#     (ii) Add an optional query parameter status to GET/tasks to filter tasks. Run the application using Uvicorn and demonstrate the end points through Swagger UI(/docs).
    
# Q2. Perform the following tasks using Git commands on your local machine:
# (i) Create a folder named task-traker api and initialise it as a git repository
# (ii) Add app.py,requirements.txt, and README.md . Create a .gitignore filethat excludes .venv/,__pycache__/, .env, and *.pyc.
# (iii) Stage the files and create the first commit with ameaning ful commit message on the main branch.
# (iv) Push the code.

# (b) Perform the following Git operations.
# (i) Create a branch named feature-task-filter.Make a change in app.py then commit the change on the branch.
# (ii) Switch back to main and merge feature -task-filter.
# (iii) Show the commands used and the ouputs of git log --online--graph and git branch.

# Q3.GitHub Actions CI/CD
# For the FastAPI task-tracker project,create a GitHub Actions workflow file at .github/workflows/ci-cd.yml that:
# (i) Runs on push to main and pull request to main.
#  (ii) Uses ubuntu-latest, checks out the repository,and sets up Python 3.11.
# (iii) Installs the dependencies from requierments.txt and runs the project tests using pytest.
# (iv) Push the workflow to Github and demonstrate a sucessfull workflow run. Include the workflow file and screenshots showing run status and test resultys.


# Q4. Dockerise your FastAPI task-traker application:
# (i) Create a Dockerfile using python:3.11-slim as the base image.set an appropriate working directory ,copy requierments.txt and install dependencies , copy the application code ,expose port 8000 , and start the application using uvicorn.
# (ii) create a .dockerignore file to exclude .git/, .venv/ , __pycache__/, and .env
# (b) Execute the following Docker commands on your local machine:
# (i) Build the image with the name task-tracker-api and tag it latest.
# (ii) Run a container named task-tracker - container in detached mode and map host port 8080 to container port 8000.
# (iii) veridy the running container,open the application documentation in a browser , view the container logs, and then stop and remove the container.
# (iv) include screenshots of the successfull image build,running,container,and browser response.


