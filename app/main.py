from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Cafe(BaseModel):
    id: int
    name: str
    address: str
    total_seats: int
    free_seats: int

cafes = [
    Cafe(id=1, name="Coffee One", address="Yashnobod 1", total_seats=20, free_seats=5),
    Cafe(id=2, name="Game Zone", address="Yashnobod 2", total_seats=30, free_seats=0),
    Cafe(id=3, name="Tea House", address="Yashnobod 3", total_seats=15, free_seats=10),
]
@app.get("/cafes")
def get_cafes():
    return cafes
@app.get("/cafes/{cafe_id}")
def get_cafe(cafe_id: int):
    for cafe in cafes:
        if cafe.id == cafe_id:
            return cafe
    raise HTTPException(status_code=404, detail="Cafe not found")
def get_cafes(min_free_seats: int = 0):
    return [c for c in cafes if c.free_seats >= min_free_seats]
