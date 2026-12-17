import mysql.connector
from create import booking_id
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")
def get_all_rooms():
    connection=get_connection()
    try:
        cursor=connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM teams ORDER BY id")
        return cursor.fetchall()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
        
def create_teams(team):
    connection=get_connection()
    try:
        cursor=connection.cursor()
        cursor.execute("INSERT INTO teams (name,players_count)  VALUES (%s,%s)",
                       (team.name, team.players_count))
        nuw_id=cursor.lastrowid
        connection.commit()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)   
    finally:
        connection.close()
    return nuw_id
def get_teams(teams_id):
    connecthio=get_connection()
    try:
        cursor=connecthio.cursor()
        cursor.execute("SELECT * FROM teams WHERE id=%s",(teams_id,))
        return cursor.fetchone()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connecthio.close()
def delete_teams(team_id):
    connection=get_connection()
    try:
        for i in booking_id:
            if i["team_id"]==team_id:
                 raise HTTPException(status_code=409,detail="No such ID delete")
        cursor=connection.cursor()
        cursor.execute("DELETE FROM teams WHERE id =%s",(team_id,))
        connection.commit()
        return "Deletion performed"
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
        
        
def put(team_id,team):
    connction=get_connection()
    try:
        cursor=connction.cursor()
        cursor.execute("UPDATE teams SET  name=%s,players_count=%s  WHERE id=%s ",
        (team.name,team.players_count,team_id))
        connction.commit()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connction.close()
    x=get_teams(team_id)
    return x