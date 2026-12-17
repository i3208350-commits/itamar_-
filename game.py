import mysql.connector
from fastapi import HTTPException
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")
    