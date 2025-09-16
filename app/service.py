from app.routes import Blueprint_group

from app import create_app


app = create_app()
app.blueprint(Blueprint_group)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
