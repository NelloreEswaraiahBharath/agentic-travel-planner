from pydantic import BaseModel

class Flight(BaseModel):
    airline: str
    source: str
    destination: str
    price: int
