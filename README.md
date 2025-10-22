# First FastAPI — Todo API

Small example FastAPI project that implements an in-memory Todo list with CRUD operations.

Files
- [main.py](main.py) — application code (FastAPI instance and endpoints)
- [requirements.txt](requirements.txt) — Python dependencies
- [.gitignore](.gitignore)

Quick links to symbols in the code
- FastAPI app: [`main.api`](main.py)
- Models: [`main.Priority`](main.py), [`main.TodoBase`](main.py), [`main.TodoCreate`](main.py), [`main.Todo`](main.py), [`main.TodoUpdate`](main.py)
- Data: [`main.all_todos`](main.py)
- Endpoints: [`main.get_todo`](main.py), [`main.get_todos`](main.py), [`main.create_todo`](main.py), [`main.update_todo`](main.py), [`main.delete_todo`](main.py)

Table of contents
- Overview
- Requirements
- Install
- Run
- API endpoints
- Example requests
- Notes & suggestions

Overview
This project demonstrates a minimal FastAPI app that stores Todos in-memory in the [`main.all_todos`](main.py) list and exposes standard CRUD endpoints implemented in [main.py](main.py). Models are defined with Pydantic and an IntEnum priority type.

Requirements
The project includes a [requirements.txt](requirements.txt). Typical required packages (minimum) are:
- fastapi
- uvicorn
- pydantic

Install (recommended)
1. Create a virtual environment:
   ```sh
   python -m venv .venv
   ```
2. Activate it:
   - Windows:
     ```sh
     .venv\Scripts\activate
     ```
   - macOS / Linux:
     ```sh
     source .venv/bin/activate
     ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

Run
Start the app using this command:
```sh
fastapi dev main.py
```
Default dev server will be at http://127.0.0.1:8000

Open interactive API docs:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

API endpoints (implemented in [main.py](main.py))
- GET /todo/{todo_id} — get a single todo
  - Handler: [`main.get_todo`](main.py)
  - Response model: [`main.Todo`](main.py)
  - 404 if not found
- GET /todos — list all todos or first n todos (query param first_n)
  - Handler: [`main.get_todos`](main.py)
  - Response model: List[`main.Todo`](main.py)
- POST /todos — create a todo
  - Handler: [`main.create_todo`](main.py)
  - Request model: [`main.TodoCreate`](main.py) (inherits from [`main.TodoBase`](main.py))
  - Response: created [`main.Todo`](main.py)
- PUT /todo/update/{todo_id} — update fields of a todo
  - Handler: [`main.update_todo`](main.py)
  - Request model: [`main.TodoUpdate`](main.py) (all fields optional)
  - Response: updated [`main.Todo`](main.py)
- DELETE /todos/{todo_id} — delete a todo
  - Handler: [`main.delete_todo`](main.py)
  - Response: deleted [`main.Todo`](main.py)

Models
- [`main.Priority`](main.py] — IntEnum: HIGH = 1, MEDIUM = 2, LOW = 3
- [`main.TodoBase`](main.py) — base Pydantic model: todo_name, description, priority
- [`main.TodoCreate`](main.py) — same as TodoBase for creation
- [`main.Todo`](main.py) — extends TodoBase adding todo_id
- [`main.TodoUpdate`](main.py) — all optional fields for partial updates

Example curl requests
- List todos:
  ```sh
  curl http://127.0.0.1:8000/todos
  ```
- Get todo with id 1:
  ```sh
  curl http://127.0.0.1:8000/todo/1
  ```
- Create a todo:
  ```sh
  curl -X POST http://127.0.0.1:8000/todos \
    -H "Content-Type: application/json" \
    -d '{"todo_name":"Walk dog","description":"Walk for 30 minutes","priority":3}'
  ```
- Update a todo:
  ```sh
  curl -X PUT http://127.0.0.1:8000/todo/update/1 \
    -H "Content-Type: application/json" \
    -d '{"description":"Go to the park"}'
  ```
- Delete a todo:
  ```sh
  curl -X DELETE http://127.0.0.1:8000/todos/1
  ```

Notes & suggestions
- Storage is in-memory ([`main.all_todos`](main.py)). Data will reset when the server restarts. For production use, swap to a persistent store (database).
- Input validation and schemas are implemented via Pydantic models in [main.py](main.py).
- Add tests and CI, and sanitize [requirements.txt](requirements.txt) if encoding issues are present.

.gitignore
- The project ignores a local virtualenv folder `.venv` and Python cache `__pycache__` via [.gitignore](.gitignore).

