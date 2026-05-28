# Movie Recommendation API

A beginner-friendly backend project built using FastAPI, SQLite, SQLAlchemy, and Pydantic.

## Features

- Add Movie
- Get All Movies
- Get Single Movie
- Update Movie
- Delete Movie

## Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

## Run Project

Activate virtual environment:

```bash
venv\Scripts\activate
```

Run server:

```bash
uvicorn main:app --reload
```

## API Documentation

Open Swagger Docs:

http://127.0.0.1:8000/docs

## Project Structure

movie_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── requirements.txt
├── README.md
├── .gitignore
