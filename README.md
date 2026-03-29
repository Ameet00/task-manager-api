
# Task Manager API

 # Task Manager API


REST API за управление на задачи, изграден с FastAPI и Python.

## Технологии
- Python
- FastAPI
- Pydantic

## Стартиране
```bash
uvicorn main2:app --reload
```

## Endpoints
- GET / - начална страница
- GET /tasks - всички задачи
- POST /tasks - добави задача

- DELETE /tasks/{id} - изтрий задача

- DELETE /tasks/{id} - изтрий задача


## Database MySQL
Добавена е база от данни , които прави промени в реално време