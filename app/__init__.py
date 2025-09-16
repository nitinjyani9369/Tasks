from sanic import Sanic


def create_app():
    app = Sanic("Task_Manager")
    return app
