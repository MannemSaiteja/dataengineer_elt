from configurations import db_connect, table_name
from models import WeatherData
import json


def insert_data(response):

    try:
        city_1 = response['location']['name']
        state_1 = response['location']['region']
        country_1 = response['location']['country']
        temperature = response["current"]['temp_c']
        humidity_1 = response['current']['humidity']
        wind_speed = response['current']['wind_kph']
    except Exception as e:
        return f'exception while collecting data from response: {str(e)}'
    try:
        weather_model = WeatherData(city=city_1, state=state_1, country=country_1, temperature_c=temperature,
                                    humidity=humidity_1, wind_speed_kph=wind_speed)
        conn = db_connect()
        cursor = conn.cursor()
        query = f"""
                    insert into {table_name} 
                    (city, state, country, temperature_c, humidity, wind_speed_kph, raw_data)
                    values(%s, %s, %s, %s, %s, %s, %s)
                """
        response = json.dumps(response)
        try:
            cursor.execute(query, (weather_model.city, weather_model.state, weather_model.country, weather_model.temperature_c,
                                   weather_model.humidity, weather_model.wind_speed_kph, response))
            conn.commit()
            print({"status": "success", "city": city_1})
            return {"status": "successfully loaded data into mysql", "city": city_1}
        except Exception as e:
            print({"status": "error at execution", "message": str(e)})
            return {"status": "error while loading data into mysql", "message": str(e)}
        finally:
            cursor.close()
            conn.close()
    except Exception as e:
        print("exception at weather_data_db:", str(e))
        return f"exception at weather_data_db:{str(e)}"


# insert_data("s")

