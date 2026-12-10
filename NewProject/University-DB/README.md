# University-DB (FastAPI + MySQL/MariaDB)

A beginner-friendly CRUD API with four tables. All primary-key IDs are entered manually; they are **not auto-incremented**.

## Project files

- `main.py` — FastAPI application and API endpoints
- `database.py` — database connection and session creation
- `model.py` — SQLAlchemy table definitions and relationships
- `schemas.py` — Pydantic request/response schemas
- `crud.py` — create, read, update and delete database functions
- `requirements.txt` — Python dependencies
- `.env.example` — example database connection setting

## Tables and relationships

- `departments`: one department can have many students and courses.
- `students`: each student belongs to one department.
- `courses`: each course belongs to one department.
- `enrollments`: connects students and courses; each enrollment belongs to one student and one course.

The foreign keys mean that a student/course must refer to an existing department, and an enrollment must refer to an existing student and course.

## 1. Create the database

Start your MySQL/MariaDB server, open a SQL client, and run:

```sql
CREATE DATABASE university_db;
```

The application creates the four tables automatically when it starts. It does not create the database itself.

## 2. Configure the connection

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Edit `.env` and replace `YOUR_PASSWORD` with your database password. Change `root` too if you use a different database username.

If your password contains URL-reserved characters (for example `@`, `/` or `#`), URL-encode those characters in the connection URL.

## 3. Install dependencies

From this project directory, activate the Python environment you want to use, then run:

```bash
pip install -r requirements.txt
```

## 4. Start the API

```bash
uvicorn main:app --reload
```

Open the interactive API documentation at:

- http://127.0.0.1:8000/docs

You can test all endpoints from that page.

## 5. Suggested order for adding sample data

Because of the foreign keys, create records in this order:

1. Department
2. Student and Course
3. Enrollment

Example request bodies:

### POST `/departments`

```json
{
  "DepartmentID": 1,
  "DepartmentName": "Information Technology"
}
```

### POST `/students`

```json
{
  "StudentID": 101,
  "FirstName": "Pranav",
  "LastName": "Patil",
  "Email": "pranav@example.com",
  "DepartmentID": 1
}
```

### POST `/courses`

```json
{
  "CourseID": 201,
  "CourseName": "Database Management Systems",
  "Credits": 4,
  "DepartmentID": 1
}
```

### POST `/enrollments`

```json
{
  "EnrollmentID": 301,
  "StudentID": 101,
  "CourseID": 201,
  "Semester": "Semester 5",
  "Grade": "A"
}
```

## Available endpoints

Each resource (`departments`, `students`, `courses`, `enrollments`) has the following endpoints:

| Method | Path pattern | Purpose |
|---|---|---|
| POST | `/<resource>` | Create a record |
| GET | `/<resource>` | Get all records |
| GET | `/<resource>/{id}` | Get one record |
| PUT | `/<resource>/{id}` | Replace/update a record |
| DELETE | `/<resource>/{id}` | Delete a record |

For PUT, send all fields required by that resource's `Create` schema. IDs are manually supplied in POST bodies. For PUT, the ID in the URL identifies the row being updated.

Database constraint problems (duplicate IDs/emails/names or missing foreign-key references) return HTTP 409. A record that cannot be deleted because another table references it will also return HTTP 409. Delete dependent enrollment/student/course records before deleting their parent records.
