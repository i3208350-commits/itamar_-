import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="escape_room_db")


def init_db():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS rooms (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                difficulty VARCHAR(100) NOT NULL,
                duration_minutes INT NOT NULL,
                max_players INT NOT NULL,
                is_active BOOLEAN NOT NULL);
                
        CREATE TABLE IF NOT EXISTS teams (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            players_count INT);
        
        CREATE TABLE IF NOT EXISTS puzzles (
            id INT AUTO_INCREMENT PRIMARY KEY,
            room_id INT  NOT NULL,
            question VARCHAR(100) NOT NULL,
            answer VARCHAR(100) NOT NULL,
            puzzle_type  VARCHAR(100) NOT NULL,
            hint  VARCHAR(100) NOT NULL);
         CREATE TABLE IF NOT EXISTS bookings  (
            id INT AUTO_INCREMENT PRIMARY KEY,
            room_id  INT  NOT NULL,
            team_id  INT  NOT NULL,
            start_time  DATETIME NOT NULL,
            status  VARCHAR(100) NOT NULL);
         CREATE TABLE IF NOT EXISTS games  (
            id INT AUTO_INCREMENT PRIMARY KEY,
            booking_id INT  NOT NULL,
            status   VARCHAR(100) NOT NULL,
            time_used DATETIME NOT NULL,
            hints_used   VARCHAR(100) NOT NULL,
            mistakes    VARCHAR(100) NOT NULL,
            solved_count  INT  NOT NULL,
            score INT  NOT NULL);
        
         CREATE TABLE IF NOT EXISTS game_puzzles  (
            id  INT AUTO_INCREMENT PRIMARY KEY,
            game_id  INT  NOT NULL,
            puzzle_id  INT  NOT NULL,
            is_solved  BOOLEAN NOT NULL,
            hint_used  BOOLEAN NOT NULL)""")           
    finally:
        connection.close()


def get_rooms():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM rooms ORDER BY id")
        return cursor.fetchall()
    finally:
        connection.close()
def get_team():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT* FROM teams  ORDER BY id")
        return cursor.fetchall()
    finally:
        connection.close()
def get_booking():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM bookings ORDER BY id")
        return cursor.fetchall()
    finally:
        connection.close()
def get_games():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT id FROM games  ORDER BY id")
        return cursor.fetchall()
    finally:
        connection.close()
def get_puzzles():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT id FROM puzzles    ORDER BY id")
        return cursor.fetchall()
    finally:
        connection.close()           
rooms_id=get_rooms()
team_id=get_team()
booking_id=get_booking()
game_id=get_games()
puzzle_id=get_puzzles()
# print(booking_id)