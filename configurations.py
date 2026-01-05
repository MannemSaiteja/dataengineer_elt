from dotenv import load_dotenv
import os
import mysql.connector as mc

load_dotenv(".env")

weather_api_key = os.getenv("weather_api_key")
url = os.getenv("url")
table_name = os.getenv("tb_name")

def db_connect():
    return mc.connect(
        host=os.getenv("db_host"),
        user=os.getenv("db_user"),
        password=os.getenv("db_password"),
        database=os.getenv("db_name")
    )


