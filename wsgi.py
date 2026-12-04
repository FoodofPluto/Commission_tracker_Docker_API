from task_tracker.__init__ import create_app

app = create_app("development")

if __name__ == "__main__":
    app.run()