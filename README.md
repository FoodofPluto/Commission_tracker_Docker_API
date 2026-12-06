# Commission Tracker API v3

Backend REST API for BE 106 where authenticated users can register, log in, and create, view, update, and delete their own commissions.

---

## Live Production Deployment

* **Live Production URL:** `https://commission-tracker-api-nill.onrender.com` (listening on port `10000`)
* **Database:** Production connects to **Supabase** PostgreSQL via the IPv4-compatible **Session Pooler** URI configured in Render's `DATABASE_URL` environment variable.
* **Automatic Migrations:** Schema migrations run automatically on container startup via the `Dockerfile` `CMD` instruction (`flask db upgrade`) before Gunicorn serves traffic.
* **Application Structure:** Root-level `wsgi.py` imports `create_app` from the `task_tracker` package, served by Gunicorn.

---

## Pathway 1: Local Setup with Docker Compose

### Prerequisites
* [Git](https://git-scm.com) installed
* [Docker Desktop](https://www.docker.com) installed and running

### 1. Clone the Repository
Open PowerShell, navigate to an empty directory, and clone the repository:
```powershell
git clone https://github.com/FoodofPluto/Commission_tracker_Docker_API
cd Task_tracker_Docker_API
```

### 2. Configure Environment Variables (`.env`)
Copy `.env.example` to `.env` in the project root:
```powershell
Copy-Item .env.example .env
```
Your `.env` file uses the following variables (do not commit `.env`; it is ignored by Git):
```env
POSTGRES_USER=task_user
POSTGRES_PASSWORD=task_password
POSTGRES_DB=task_db
DATABASE_URL=postgresql+psycopg://task_user:task_password@db:5432/task_db
SECRET_KEY=replace-with-your-secret-key
JWT_SECRET_KEY=replace-with-your-jwt-secret
FLASK_APP=wsgi:app
PORT=8000
```

### 3. Build and Start the Containers
```powershell
docker compose up --build -d
```
This starts:
* **`web`**: Flask API served by Gunicorn on port `8000` (runs `flask db upgrade` automatically on startup)
* **`db`**: PostgreSQL 16 database with persistent volume storage

Check the logs to confirm the server is listening:
```powershell
docker compose logs web
```
Your local API is available at: **`http://localhost:8000`**

### 4. Stop and Restart (Persistence Check)
```powershell
# Stop containers (database volume persists)
docker compose down

# Restart containers
docker compose up -d
```

---

## Pathway 2: Local Setup with Python Virtual Environment [Without Docker]

1. **Create and activate a virtual environment (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Configure `.env`:** Create a `.env` file pointing `DATABASE_URL` to your local SQLite or PostgreSQL database and setting `JWT_SECRET_KEY` and `FLASK_APP=wsgi:app`.
4. **Run database migrations and start the server:**
   ```powershell
   flask db upgrade
   flask run
   ```

---

## API Endpoints Reference

| Path | Method | Purpose | Visibility | Success | Errors |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `/auth/register` | `POST` | Register a new user | Public | `201 Created` | `400` |
| `/auth/login` | `POST` | Authenticate and receive JWT | Public | `200 OK` | `400, 401` |
| `/me` | `GET` | Get current user profile | Logged-in only | `200 OK` | `401, 403, 404` |
| `/me` | `PATCH` | Update current user profile | Logged-in only | `200 OK` | `400, 401, 403` |
| `/commissions` | `POST` | Create a new commission | Logged-in only | `201 Created` | `400, 401, 403` |
| `/commissions` | `GET` | List user's commissions (paginated) | Logged-in only | `200 OK` | `401, 403` |
| `/commissions/<int:id>` | `GET` | Get a single commission by ID | Logged-in only | `200 OK` | `401, 403, 404` |
| `/commissions/<int:id>` | `PATCH` | Update a commission by ID | Logged-in only | `200 OK` | `400, 401, 403, 404` |
| `/commissions/<int:id>` | `DELETE` | Delete a commission by ID | Logged-in only | `204 No Content` | `400, 401, 403, 404` |

---

## Request Payload Formats

### Register & Login (`POST /auth/register`, `POST /auth/login`)
* `username`: Required string (3–16 characters)
* `password`: Required string

```json
{
  "username": "example_user",
  "password": "StrongPassword123!"
}
```

### Create Commission (`POST /commissions`)
Include header: `Authorization: Bearer <your-jwt-token>`
* `title`: Required non-empty string
* `price`: Required valid number (float)
* `status`: Required non-empty string (e.g., `"pending"`, `"in progress"`, `"completed"`)
* `due_date`: Optional string (`MM-DD-YYYY`)

```json
{
  "title": "Logo Design Commission",
  "status": "pending",
  "price": 150.00,
  "due_date": "12-15-2026"
}
```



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

