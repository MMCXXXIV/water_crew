# Backend Tech Stack Overview

When running `pip install fastapi uvicorn sqlmodel`, we install the three core packages that power our Python backend:

## 1. `fastapi` (The Brain / Traffic Controller)
* **What it is:** A modern Python web framework.
* **What it does:** 
  * Listens for incoming API requests from the React frontend (e.g., *"get all jobs"*, *"mark job #3 as Done"*).
  * Validates incoming data types automatically (e.g., ensuring `job_id` is an integer).
  * Formats outgoing data into clean JSON responses.
  * Auto-generates the interactive `/docs` testing interface.

## 2. `uvicorn` (The Engine / Web Server)
* **What it is:** An ASGI web server for Python.
* **What it does:** 
  * Standard Python scripts cannot listen to network ports or handle HTTP web traffic directly.
  * `uvicorn` sits in front of our code, catches HTTP requests from the browser/network, passes them into `fastapi`, and sends the response back out.

## 3. `sqlmodel` (The Database Translator)
* **What it is:** An ORM (Object-Relational Mapper) built on top of SQLAlchemy and Pydantic.
* **What it does:** 
  * Bridges the gap between Python classes (`class Job`) and SQL database tables.
  * Translates Python code into safe SQL queries automatically—allowing us to develop locally with **SQLite** and switch to **PostgreSQL** in production without rewriting database queries.

---

## Request Lifecycle Flow

```text
Browser (React Web App) ──▶ Uvicorn (Web Server) ──▶ FastAPI (Routing & Validation) ──▶ SQLModel (Database)

