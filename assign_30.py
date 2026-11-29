
from fastapi import FastAPI

app = FastAPI()

class TaskNotFound(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id


@app.exception_handler(TaskNotFound)
def not_found_handler(request: Request, exc: TaskNotFound):
    message = f"Task {exc.task_id} does not exist"
    body = {"error": message}

    return JSONResponse(status_code=404, content=body)


def find_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t

    raise TaskNotFound(task_id)


@app.get("/task/{task_id}")
def get_task(task_id: Annotated[int, Path(gt=0)]):
    return find_task(task_id)