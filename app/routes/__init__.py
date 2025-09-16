from sanic import Blueprint

from app.routes.tasks import task

Blueprint_group = Blueprint.group(task,)