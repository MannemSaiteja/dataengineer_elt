from pydantic import BaseModel


# models.py defines the schema
# Pydantic acts as your "gatekeeper." If the API response doesn't match this structure, it will throw an error,
# preventing "dirty" data from entering your ELT pipeline.

class Products(BaseModel):
    id: int
    product: str
    price: float
    description: str

""" in simple pydantic validates the data"""

class WeatherData(BaseModel):
    city: str
    state: str
    country: str
    temperature_c: float
    humidity: int
    wind_speed_kph: float

