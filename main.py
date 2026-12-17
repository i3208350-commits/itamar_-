gfrom fastapi import FastAPI,HTTPException
import data_rooms
from model import Room,Team,Puzzles,Booking
import data_teams
import data_puzzles
import data_booking
app = FastAPI()


@app.get("/rooms")
def get_all_rooms():
    return data_rooms.get_all_rooms()
@app.post("/rooms")
def create_rooms(room:Room):
    return data_rooms.create_rooms(room)
@app.get("/rooms/{room_id}")
def get_room(room_id):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_rooms.get_room(room_id)
@app.delete("/rooms/{room_id}")
def delete_room(room_id):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_rooms.delete_room(room_id)
@app.put("/rooms/{room_id}")
def update_room(room_id, room:  Room):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_rooms.update_room(room_id, room)
@app.patch("/rooms/{room_id}/active")
def is_active(room_id):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_rooms.is_active(room_id)
@app.post("/teams")
def create_teams(team:Team):
    return data_teams.create_teams(team)
@app.get("/teams")
def get_all_rooms():
    return data_teams.get_all_rooms()
@app.get("/teams/{team_id}")
def get_teams(teams_id):
    if not get_teams(teams_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_teams.get_teams(teams_id)

@app.put("/teams/{team_id}")
def put(team_id,team:Team):
    if not get_teams(teams_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_teams.put(team_id,team)
@app.delete("/teams/{team_id}")
def delete_teams(team_id):
    if not get_teams(teams_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_teams.delete_teams(team_id)
@app.post("/rooms/{room_id}/puzzles")
def post_puzzles(puzzle:Puzzles,room_id):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_puzzles.post_puzzles(puzzle,room_id)
    
@app.get("/rooms/{room_id}/puzzles")
def get_all_puzzles(room_id:int):
    if not data_rooms.get_room(room_id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_puzzles.get_all_puzzles(room_id)

@app.put("/puzzles/{puzzle_id}")
def put_puzzles(puzzle_id,puzzles:Puzzles):
    return data_puzzles.put_puzzles(puzzle_id,puzzles)

@app.delete("/puzzles/{puzzle_id}")
def delete_puzzles(puzzle_id):
    return data_puzzles.delete_puzzles(puzzle_id)


@app.get("/bookings")
def get_all_booking():
    if not data_booking.get_booking(id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_booking.get_all_booking()
@app.get("/bookings/{id}")
def get_booking(id:int):
    if not data_booking.get_booking(id):
        raise HTTPException(status_code=404,detail="No such ID found")
    return data_booking.get_booking(id)
@app.post("/bookings")
def post_booking(booking :Booking):
    return data_booking.post_booking(booking,status="open")

@app.patch("/bookings/{id}/cancel")
def cancel_booking(id):
    return data_booking.patch(id)

@app.post("/bookings/{booking_id}/start")
def start_game(booking_id, status, time_used, hints_used, mistakes,
solved_count, score):
    
    return data_booking.start_game(booking_id, status, time_used, hints_used, mistakes,
solved_count, score)
# @app.post("/games/{game_id}/puzzles/{puzzle_id}/answer")

# @app.post("/games/{game_id}/puzzles/{puzzle_id}/hint")