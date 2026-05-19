from pydantic import BaseModel

class Hotel(BaseModel):
    name: str
    city: str
    rating: float
