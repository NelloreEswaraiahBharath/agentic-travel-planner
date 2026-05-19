from pydantic import BaseModel

class Itinerary(BaseModel):
    day: int
    activity: str
