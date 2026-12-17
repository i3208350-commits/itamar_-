import mysql.connector
from create import rooms_id,team_id,booking_id
from fastapi import HTTPException
from datetime import datetime,timedelta
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")
def get_all_booking():
    connection=get_connection()
    try:
        cursor=connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM bookings ORDER BY id")
        return cursor.fetchall()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
        
def get_booking(booking_id):
    connecthio=get_connection()
    try:
        cursor=connecthio.cursor(dictionary=True)
        cursor.execute("SELECT * FROM bookings WHERE id=%s",(booking_id,))
        return cursor.fetchone()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connecthio.close()
        
# def cancel_booking(id):

def post_booking(booking,status):
    connection=get_connection()
    try:
        for i in rooms_id:
           
            if i["is_active"]!=False:
                raise HTTPException(status_code=409,detail="The room is not in use")
            for r in team_id:
                if team_id[r]['players_count'] >i['max_players']:
                    raise HTTPException(status_code=409,detail="The room is not in use")
                for g in range(len(rooms_id)):
                    t=booking.start_time
                    d=t+timedelta(minutes=rooms_id[g]["duration_minutes"])
                    p=t-timedelta(minutes=rooms_id[g]["duration_minutes"])
                
                for i in booking_id:
                    if i["room_id"]==booking.room_id and i["start_time"]+timedelta(minutes=rooms_id[0]["duration_minutes"])==d:
                        raise HTTPException(status_code=409,detail="The room is not in free")
                    if i["room_id"]==booking.room_id and  i["start_time"]-timedelta(minutes=rooms_id[0]["duration_minutes"])==d:
                        raise HTTPException(status_code=409,detail="The room is not in free")
                cursor=connection.cursor()
                cursor.execute("INSERT INTO bookings (room_id,team_id,start_time,status) VALUES (%s,%s,%s,%s)",
                            (booking.room_id, booking.team_id, booking.start_time,status))
                connection.commit()
                nwe_booking=cursor.lastrowid
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
    return get_booking(nwe_booking)
def patch(book_id):
    connection=get_connection()
    try:
        book=get_booking(book_id)
        t=book['start_time']
        u=datetime.now()
        print(u)
        if t>=u:
            cursor=connction.cursor()
            cursor.execute("UPDATE bookings SET  status=%s WHERE id=%s ",
            ("CANCELLED" ,book_id))
            connction.commit()
    
    except:
        connection.rollback()
        
        raise HTTPException(status_code=409,detail="The room is not in free")
    finally:
        connection.close()
            
def start_game(booking_id, status, time_used, hints_used, mistakes,
solved_count, score):
    
    connection=get_connection()
    try:
        x=get_booking(booking_id)
        patch(x)
        for i in x:
            if i["start"]<datetime.now():
                raise HTTPException(status_code=409,detail="The room is not in free")
            cursor=connection.cursor()
            print("llll")
            cursor.execute("INSERT INTO games (booking_id, status, time_used, hints_used, mistakes,solved_count, score) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                        (booking_id, status, time_used, hints_used, mistakes,solved_count, score))
                        
            connection.commit()
            nwe_game=cursor.lastrowid
            print(nwe_game)
        # except Exception as e:
        #     print(e)
        #     connection.rollback()
        #     raise HTTPException(status_code=500)
    finally:
        connection.close()
    return (nwe_game)
