
from flask import Flask
from task_tracker.tasks.main import main_bp
from task_tracker.tasks.auth import auth_bp

print("Loaded tasks.__init__, __name__:", __name__)



