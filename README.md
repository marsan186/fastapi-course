# FastAPI Project

A lightweight REST API built with FastAPI and Uvicorn.

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/marsan186/fastapi-course.git
   cd fastapi-course
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # On Linux/macOS:
   source .venv/bin/activate
   # On Windows:
   .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Server

* **Development (with auto-reload):**
  ```bash
  fastapi dev main.py
  # Or directly with Uvicorn:
  uvicorn main:app --reload
  ```

* **Production:**
  ```bash
  fastapi run main.py
  # Or directly with Uvicorn:
  uvicorn main:app --host 0.0.0.0 --port 8000
  ```

## API Documentation

Once the server is running, access the interactive docs at:
* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc:** `http://127.0.0.1:8000/docs`
