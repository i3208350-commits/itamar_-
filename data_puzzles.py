import mysql.connector
from fastapi import HTTPException
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")
    
def get_all_puzzles(room_id):
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM puzzles WHERE room_id=%s",(room_id,))
        return cursor.fetchone()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
               
    finally:
        connection.close() 
        
def post_puzzles(puzzle,room_id):
    connection=get_connection()
    try:
        if puzzle.puzzle_type=="TEXT":
            puzzle.answer=puzzle.answer.strip().lower()
        if puzzle.puzzle_type=="NUMBER":
            puzzle.answer=int(puzzle.answer)
        cursor=connection.cursor()
        cursor.execute("INSERT INTO puzzles (room_id, question, answer, puzzle_type, hint) VALUES (%s, %s, %s, %s, %s)",
                       (room_id, puzzle.question, puzzle.answer, puzzle.puzzle_type, puzzle.hint))
                       
        connection.commit()
        nwe_puzzles=cursor.lastrowid
        print(nwe_puzzles)
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
    return get_all_puzzles(room_id)
def delete_puzzles(puzzle_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM puzzles  WHERE id = %s", (puzzle_id,))
        connection.commit()
        return cursor.rowcount > 0
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connection.close()
        
        
def put_puzzles(puzzle_id,puzzles):
    connction=get_connection()
    try:
        cursor=connction.cursor()
        cursor.execute("UPDATE puzzles  SET  question=%s,answer=%s,puzzle_type=%s,hint=%s  WHERE id=%s ",
        (  puzzles.question, puzzles.answer, puzzles.puzzle_type, puzzles.hint,puzzle_id))
        connction.commit()
    except:
        connection.rollback()
        raise HTTPException(status_code=500)
    finally:
        connction.close()
    x=get_all_puzzles(puzzle_id)
    return x

# def check_answer():
    