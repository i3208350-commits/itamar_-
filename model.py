from pydantic import BaseModel,Field
from typing import Literal 
from datetime import datetime,timedelta
class Room(BaseModel):
    name: str=Field(min_length=1)
    difficulty :Literal["EASY" , "MEDIUM" ,"HARD"]
    duration_minutes:int  =Field(ge=0)
    max_players: int=Field(ge=2)
    is_active :bool

class Team(BaseModel):
    name :str=Field(min_length=1)
    players_count :int=Field(ge=0) 
    
    

class Puzzles(BaseModel):
     
     question: str
     answer: str=Field(min_length=1)
     puzzle_type: Literal["TEXT","NUMBER"]
     hint :str=Field(min_length=1)
     
class Booking(BaseModel):
    room_id:int
    team_id: int
    start_time :datetime
    status:str
    