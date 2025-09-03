from fastapi import FastAPI

app = FastAPI()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

class Characteristic(BaseModel):
    max_speed: float
    max_fuel_capacity: float

class Car(BaseModel):
    identifier: str
    brand: str
    model: str
    characteristics: Characteristic

app = FastAPI()

cars_in_memory: List[dict] = []

@app.get("/ping")
def ping():
    return "pong"

@app.post("/cars", status_code=201)
def create_cars(cars: List[Car]):
    global cars_in_memory
    cars_in_memory = [car.dict() for car in cars]
    return

@app.get("/cars")
def get_cars():
    return cars_in_memory

@app.get("/cars/{id}")
def get_car(id: str):
    for car in cars_in_memory:
        if car["identifier"] == id:
            return car
    raise HTTPException(status_code=404, detail="The car with the provided id does not exist or was not found")
    