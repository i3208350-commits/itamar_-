import mysql.connector
from create import booking_id
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")
def get_all_rooms():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM rooms ORDER BY id")
        return cursor.fetchall()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()  
def create_rooms(room):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO rooms (name, difficulty,duration_minutes,max_players,is_active ) VALUES (%s, %s, %s, %s, %s)",
            (room.name, room.difficulty,room.duration_minutes,room.max_players,room.is_active))
        connection.commit()
        new_id = cursor.lastrowid
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
    return (new_id)

def update_room(room_id, room):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE rooms SET name = %s, difficulty = %s, duration_minutes = %s,max_players=%s,is_active=%s WHERE id = %s",
            (room.name, room.difficulty,room.duration_minutes,room.max_players,room.is_active, room_id))
        connection.commit()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
    x=get_room(room_id)
    return x

def delete_room(room_id):
    connection = get_connection()
    try:
        for i in booking_id:
            if i["room_id"]== room_id:
                raise HTTPException(status_code=409,detail="No such ID delete")
        cursor = connection.cursor()
        cursor.execute("DELETE FROM rooms WHERE id = %s", (room_id,))
        connection.commit()
        return cursor.rowcount > 0
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
def get_room(room_id):
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM rooms WHERE id = %s", (room_id,))
        return cursor.fetchone()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
def is_active(room_id):
    x=get_room(room_id)
    
    if x["is_active"]==True:
        x["is_active"]=False
    if x["is_active"]==False:
        x["is_active"]=True
    return x
delete_room(6)