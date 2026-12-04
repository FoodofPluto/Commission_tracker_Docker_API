## Commission Tracker API v2

This project is my backend project for BE 106 where a user can track commissions that they can create, edit, and delete. Below are the pathways to run **Commission Tracker API** locally via PowerShell and Docker, as well as the live production deployment details.

---

### Local Setup & Running with Docker (PowerShell)

#### Prerequisites
* [Git](https://git-scm.com) installed
* [Docker Desktop](https://docker.com) installed and running

#### 1. Clone the Repository
Open PowerShell, navigate to an empty directory, and clone the repository:
```powershell
git clone https://github.com/FoodofPluto/Task_tracker_Docker_API
cd Task_tracker_Docker_API
```

#### 2. Configure Environment Variables (`.env`)
Copy `.env.example` to `.env` (which sets up the local PostgreSQL container credentials, database URL, Flask app entry point, and port `8000`):
```powershell
Copy-Item .env.example .env
```
*(Optional: Open `.env` and replace `SECRET_KEY` and `JWT_SECRET_KEY` with your own random strings before running.)*

#### 3. Build and Start the Containers
Build the application image and start both the Flask API (`web`) and PostgreSQL (`db`) services:
```powershell
docker compose up --build -d
```
* Database migrations (`flask db upgrade`) run automatically when the `web` container starts.
* Verify the API is running and listening on port `8000`:
  ```powershell
  docker compose logs web
  ```
* Your local API is now available at: **`http://localhost:8000`**

#### 4. Stop the Containers
When finished testing locally, shut down the containers:
```powershell
docker compose down
```

---

### Project Deployment Summary (Production)

* **Live Production URL:** `https://commission-tracker-api-nill.onrender.com` (listening on port `10000`)
* **Database Configuration:** Production connects to **Supabase** PostgreSQL using the IPv4-compatible **Session Pooler** URI configured via the `DATABASE_URL` environment variable in Render.
* **Database Migrations:** Schema migrations run automatically on container startup via the `Dockerfile` `CMD` instruction (`flask db upgrade`) before Gunicorn serves traffic.
* **Application Structure:** Root-level `wsgi.py` imports `create_app` from the `task_tracker` package (tracked directly in Git with `gunicorn` serving the application).







## Commission Tracker API v1 ##

This project is my backend project for BE 106 where a user can track commissions that they can create, edit and delete. Below are different pathways to run my app "Commission Tracker API".

## Running Commission Tracker API from Powershell using [Render, Supabase, Docker]:

Run these commands in order starting from a fresh empty directory:

- 1. Confirm you are in a fresh empty directory
pwd
ls

- 2. Clone the repository (replace with your actual GitHub repo URL)
git clone https://github.com<your-username>/<your-repo-name>.git
cd <your-repo-name>

- 3. Verify the project files are present (Dockerfile, docker-compose.yml, wsgi.py, task_tracker/)
ls

- 4. Create the .env file with required variables (redacted example values)
@"
DATABASE_URL=postgresql+psycopg://<user>:<password>@db:5432/app_db
SECRET_KEY=replace-with-random-secret-key
JWT_SECRET_KEY=replace-with-random-jwt-secret
FLASK_ENV=development
"@ | Out-File -FilePath .env -Encoding utf8

- 5. Build and start the web and database containers
docker compose up --build


## Project Deployment Summary (Commission Tracker API)

- Live Production URL: 

https://commission-tracker-api-nill.onrender.com (listening on port 10000)


- Database Configuration: 

Production connects to Supabase PostgreSQL using the IPv4-compatible Session Pooler URI configured via the DATABASE_URL environment variable in Render.

- Database Migrations: 

Schema migrations run automatically on container startup via the Dockerfile CMD instruction before serving traffic.

- Application Structure: 

Root-level wsgi.py imports create_app from the task_tracker package (tracked directly in Git with gunicorn serving the application).


## Running with Docker Compose

1. Prerequisites

- Docker
- Docker Compose (comes with recent Docker Desktop)

2. Environment setup

In the project root, create a `.env` file based on `.env.example` with at least:

```env
POSTGRES_USER=task_user
POSTGRES_PASSWORD=task_password
POSTGRES_DB=task_db
DATABASE_URL=postgresql+psycopg://task_user:task_password@db/task_db
JWT_SECRET=some-dev-secret
FLASK_APP=wsgi
FLASK_ENV=development
Do not commit your real .env file. .env is already in .gitignore.


3. Start the app and database
From the project root, run:

Bash
docker compose up --build
This will start:


web (Flask API, served by gunicorn on port 8000)
db (PostgreSQL 16)

The API will be available at:


http://localhost:8000

4. Run database migrations inside the container

-- In a separate terminal, from the same folder, run:

Bash
docker compose exec web flask --app wsgi db upgrade

This applies all Alembic migrations to the Postgres database running in Docker.


5. Verify the API
Create a user and log in (for example, using Postman). Required inputs for registration and login are "username" and "Password".

Create a commission (for example, with title "Docker Commission"):

Call:

POST http://localhost:8000/commissions

Required inputs for creating a commission are: 

{ 
    "title": "Title for commission"
    "status": "pending/not started/ done/"
    "price": [any valid float]
    "due_date": [optional] [format: MM-DD-YYYY] 
}

Call:

GET http://localhost:8000/commissions

You should get 200 OK and see the commission in the JSON response.


6. Stop and restart (persistence check)
To stop:

Bash
docker compose down
To restart:

Bash
docker compose up -d
Then call again:

Http
GET http://localhost:8000/commissions
The same commission (for example "Docker Commission") should still be present in the response.


## Git Setup ##

1. How to clone it:

The repo can be cloned through github under the url: https://github.com/FoodofPluto/task_tracker_API.git

The repo clone commands are:

git clone https://github.com/FoodofPluto/task_tracker_API.git
cd task_tracker_API

2. How to create/activate a virtualenv

For Windows: create and activate a virtualenv through Powershell. The command for creating a virtual environment in Powershell is "python -m venv venv". Once the virtual environment is created, input into powershell ".\venv\Scripts\Activate" to activate the virtual environment, symbolized by seeing (venv) in green as the first section of powershell input.

3. How to install dependencies from requirements.txt

To install all dependencies listed in a requirements.txt file, open your terminal or command prompt and run pip install -r requirements.txt. Make sure your terminal is currently pointing to the project folder where the file is saved.


4. How to run the app 

To run the app from Powershell, input "flask run" while the virtual environment is activated.

## Environment Variables ##

1. Create a .env file based on .env.example

Use the following .env variables: 

DATABASE_URL – points to the dev SQLite database.
JWT_SECRET – secret key for signing JWTs

For example:

DATABASE_URL=sqlite:///dev.db
JWT_SECRET=some-dev-secret

**REMEMBER**: Do not commit your .env file; it’s ignored by Git.

## Migration ##

This project uses Flask-Migrate / Alembic.

Here are commands to initiate and update migrations for the app:

flask db init (only first time, if not already initialized)
flask db migrate -m "message"
flask db upgrade






Path	Method	Purpose	Visibility	Success	Errors (400/401/403/404)
/auth/register	POST		public	201 Created	400
/auth/login	POST		public	200 OK	400, 401
/me	GET		logged-in only	200 OK	401, 403, 404
/me	PATCH		logged-in only	200 OK	400, 401, 403
/commissions	POST		logged-in only	201 Created	400, 401, 403
/commissions	GET		logged-in only	200 OK	401, 403
/commissions/int:id	GET		logged-in only	200 OK	401, 403, 404
/commissions/int:id	PATCH		logged-in only	200 OK	400, 401, 403, 404
/commissions/int:id	DELETE		logged-in only	204 No Content	400, 401, 403, 404


Task Tracker API – backend project in progress (branching lesson)

## Authorization (Register, Login) ##
Where auth lives: tasks/auth/__init__.py
Login behavior: 200 + JWT; 401 + INVALID_CREDENTIALS
JWT config keys: JWT_SECRET, JWT_LIFETIME_MINUTES


######

Next step: enforce ownership consistently on read-by-id (and later update/delete), deciding between 403 vs non-enumerating 404 for other users’ records.

######

ERROR OUTPUTS:
400 = bad input (details present)

401 = not authenticated (token/login issues)

403 = authenticated but not allowed (wrong owner)

404 = resource doesn’t exist (or is hidden on purpose)

######

