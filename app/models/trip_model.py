from pydantic import BaseModel

class Trip(BaseModel):
    source: str
    destination: str
    days: int
