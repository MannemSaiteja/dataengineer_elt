from fastapi import FastAPI
from models import Products
from configurations import weather_api_key, url
import requests
from weather_data_db import insert_data

app = FastAPI()

@app.get("/")
def home():
    return "welcome to home page"


# product_items = [
#     Products(id=1, product="watch", price=3000, description="looks cools"),
#     Products(id=2, product="cricket bat", price=4000, description="mrf")
# ]
#
# @app.get("/products")
# def get_all_products():
#     try:
#         return product_items
#     except Exception as e:
#         return str(e)
#
# @app.get("/single_product/{p_id}")
# def single_product(p_id: int):
#     for i in product_items:
#         if i.id == p_id:
#             return i
#     return "id not found"
#
# @app.post("/products")
# def add_products():
#     pass


@app.get("/fetch_weather/{city}")
def get_weather(city: str):
    api_url = url
    # weather api takes 3 parameters key, q & aqi
    params_1 = {
        "key": weather_api_key,
        "q": city,
        "aqi": "no"  # air quality index
    }
    try:
        response = requests.get(api_url, params=params_1).json()
        try:
            res = insert_data(response)
            return res
        except Exception as e:
            return f"exception while adding data to database: {str(e)}"
    except Exception as e:
        return f'exception while hitting the api: {str(e)}'






if __name__ == "__main__":
    import uvicorn
    uvicorn.run("routes:app", reload=True)