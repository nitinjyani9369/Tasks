from sanic import Blueprint, Request, json

from app.managers.create_task import CreateTask
from app.managers.delete_tasks import DeleteTask
from app.managers.get_tasks import GetTasks
from app.managers.storage import TasksStorage
from app.managers.update_task import UpdateTask

task = Blueprint("tasks", url_prefix="/tasks")
storage = TasksStorage()


@task.route("/", methods=["GET"])
async def get_task_list(request: Request):
    response = await GetTasks(storage).list_tasks()
    return json(response, status=200)


@task.route("/", methods=["POST"])
async def create_task(request: Request):
    payload = request.json
    title = payload["title"]
    description = payload["description"]
    response = await CreateTask(title, description, storage).create_task()
    return json(response, status=200)


@task.route("/<id:int>", methods=["PUT"])
async def update_task(request: Request, id: int):
    payload = request.json
    title = payload["title"]
    description = payload["description"]
    status = payload["status"]
    response = await UpdateTask(id, storage).update_task(title,description, status)

    return json(response)


@task.route("/<id:int>", methods=["DELETE"])
async def delete_task(request: Request, id: int):
    response = await DeleteTask(storage, id).delete_task()

    return response



