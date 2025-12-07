# goit-pythonweb-hw-08

REST API for managing contacts using FastAPI + SQLAlchemy + Alembic + PostgreSQL.  
Fully Dockerized project with hot-reload and migration support.

## 🚀 Running the Project in VS Code (Windows)

1. Open the project in **VS Code**.

2. Create `.env` in the project root:

   ```env
   POSTGRES_USER= # PostgreSQL username
   POSTGRES_PASSWORD= # PostgreSQL password
   POSTGRES_DB= # Database name
   POSTGRES_HOST= # Hostname of the DB service
   POSTGRES_PORT= # PostgreSQL port
   DATABASE_URL= # postgresql://<username>:<password>@<host>:<port>/<database>
   ```

Docker Compose automatically injects these variables into the database and FastAPI containers.

## 🐳 Run with Docker

```bash
docker compose up --build
```

## 📘 Swagger UI

Interactive API documentation:

- http://localhost:8000/docs

- http://127.0.0.1:8000/docs

## 📚 API Endpoints Overview

| Method | Endpoint                              | Description                     |
| ------ | ------------------------------------- | ------------------------------- |
| POST   | `/contacts/`                          | Create a new contact            |
| GET    | `/contacts/`                          | List all contacts (with search) |
| GET    | `/contacts/{id}`                      | Get contact by ID               |
| PATCH  | `/contacts/{id}`                      | Update existing contact         |
| DELETE | `/contacts/{id}`                      | Delete contact                  |
| GET    | `/contacts/birthdays/upcoming?days=7` | Upcoming birthdays              |

## 🛠 Alembic Migrations (Docker)

1️⃣ Create migration:

```bash
docker exec hw08-web-fastapi-contacts alembic revision --autogenerate -m "init"
```

2️⃣ Apply migration:

```bash
docker exec hw08-web-fastapi-contacts alembic upgrade head
```

3️⃣ Roll back migration:

```bash
docker exec hw08-web-fastapi-contacts alembic downgrade -1
```

## ✔ Notes

Alembic tracks only table structure, not the data inside.

Hot reload works automatically (uvicorn --reload).

All migrations created inside the container are also visible locally thanks to volume mount.
