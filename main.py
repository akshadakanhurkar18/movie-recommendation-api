from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Movie
from schemas import MovieCreate, MovieUpdate, MovieResponse

app = FastAPI()


# Database session function
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# Home API
@app.get("/")
def home():

    return {
        "message": "Movie API Running"
    }


# Get all movies
@app.get("/movies")
def get_movies(db: Session = Depends(get_db)):

    movies = db.query(Movie).all()

    return movies


# Get single movie
@app.get("/movies/{movie_id}", response_model=MovieResponse)
def get_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if movie is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )

    return movie


# Add movie
@app.post("/movies")
def add_movie(
    movie: MovieCreate,
    db: Session = Depends(get_db)
):

    new_movie = Movie(
        name=movie.name,
        rating=movie.rating
    )

    db.add(new_movie)

    db.commit()

    db.refresh(new_movie)

    return {
        "message": "Movie added successfully",
        "movie": new_movie
    }


# Update movie
@app.put("/movies/{movie_id}")
def update_movie(
    movie_id: int,
    updated_movie: MovieUpdate,
    db: Session = Depends(get_db)
):

    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if movie is None:

        return {
            "error": "Movie not found"
        }

    movie.name = updated_movie.name
    movie.rating = updated_movie.rating

    db.commit()

    db.refresh(movie)

    return {
        "message": "Movie updated successfully",
        "movie": movie
    }


# Delete movie
@app.delete("/movies/{movie_id}")
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db)
):

    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if movie is None:

        return {
            "error": "Movie not found"
        }

    db.delete(movie)

    db.commit()

    return {
        "message": "Movie deleted successfully"
    }