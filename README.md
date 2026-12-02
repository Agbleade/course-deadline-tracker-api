# Course Deadline Tracker

> 🚧 **Work in progress — early stage.** This is my first solo software project, built to strengthen my backend skills. Right now it's a basic API with in-memory storage; much more is planned (see [Roadmap](#roadmap)).

A backend for keeping track of college courses and their deadlines (assignments, quizzes, exams), so you can quickly see what's due next. Built with **Python** and **FastAPI**.

## Current Status

**Milestone 1 — Core API (in progress)**

What works so far:
- CRUD endpoints for courses
- Adding, listing, completing, and deleting deadlines for a course
- An "upcoming" endpoint that returns uncompleted deadlines due in the next N days, sorted by date

Being cleaned up now:
- Error handling and HTTP status codes
- Simplifying how IDs are stored and looked up

Data currently lives **in memory**, so it resets every time the server restarts.

## Tech Stack

- Python 3
- FastAPI
- Pydantic
- Uvicorn

## Running Locally

```bash
git clone https://github.com/YOUR-USERNAME/course-deadline-tracker-api.git
cd course-deadline-tracker-api

python -m venv myvenv
myvenv\Scripts\activate        # Windows
# source myvenv/bin/activate   # macOS/Linux

pip install fastapi uvicorn
uvicorn main:app --reload
```

Open **http://127.0.0.1:8000/docs** to try the endpoints in the browser.

## Endpoints (so far)

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/courses` | List all courses |
| `POST` | `/courses` | Create a course |
| `GET` | `/courses/{course_id}` | Get one course |
| `PUT` | `/courses/{course_id}` | Update a course |
| `DELETE` | `/courses/{course_id}` | Delete a course |
| `GET` | `/courses/{course_id}/deadlines` | List a course's deadlines |
| `POST` | `/courses/{course_id}/deadlines` | Add a deadline to a course |
| `PATCH` | `/deadlines/{deadline_id}` | Mark a deadline completed / not completed |
| `DELETE` | `/deadlines/{deadline_id}` | Delete a deadline |
| `GET` | `/deadlines/upcoming?days=7` | Upcoming uncompleted deadlines (default: next 7 days) |

These will likely change as the project grows.

## Roadmap

- [ ] **Milestone 1 — Core API:** finish cleanup (single ID per item, related deadlines removed with their course, consistent error handling)
- [ ] **Milestone 2 — Persistence:** store data in a real database
- [ ] **Milestone 3 — Testing:** automated tests with pytest
- [ ] **Milestone 4 — Users:** accounts so each student sees only their own courses
- [ ] **Milestone 5 — Deployment:** host the API in the cloud
- [ ] **Later:** a simple frontend, reminders for upcoming deadlines

## What I'm Learning

- Designing REST endpoints and using HTTP status codes correctly
- Request/response validation with Pydantic
- Structuring a backend project and using Git/GitHub along the way
