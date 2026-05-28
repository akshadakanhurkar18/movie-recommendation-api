from pydantic import BaseModel


# Schema for creating movie
class MovieCreate(BaseModel):

    name: str
    rating: int


# Schema for updating movie
class MovieUpdate(BaseModel):

    name: str
    rating: int


# Schema for response
class MovieResponse(BaseModel):

    id: int
    name: str
    rating: int

    class Config:

        from_attributes = True