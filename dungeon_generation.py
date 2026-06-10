import random
import json
from typing import Dict

class Dungeon:
    # Placeholder room id for rooms that are accessible but have not been generated yet.
    Ungenerated = "ungenerated"

    def __init__(self):
        self.n_rooms = 0
        self.rooms = {}
        self.generate_new_room("room_0", self.random_direction())
        self.currently_occupied_room = "room_0"

    def json_repr(self) -> str:
        return json.dumps({
              "n_rooms": self.n_rooms,
              "currently_occupied_room": self.currently_occupied_room,
              "rooms": self.rooms
            }, indent=2)

    def random_direction(self) -> str:
        return random.choice(["north", "south", "east", "west"])

    def default_room(self) -> Dict:
        return { "north": None, "east": None, "south": None, "west": None }

    def generate_new_room(self, starting_room_id: str, direction: str) -> str:
        """
        This method is used to generate a new room in the dungeon. It returns the room id
        of the newly created room and raises a `ValueError` if invalid parameters are passed.
        Rooms are dicts which have keys for the four cardinal directions. The values bound
        to those keys are `None` to represent an impassable wall, `self.Ungenerated` to
        represent a room that the player has not visited yet, and the room id of a different
        room to represent a room which the player has already visited at least once during
        the current run.

        @param starting_room_id - the room id of the room to which the new room is connected.
        @param direction - which direction the new room is to be situated relative to the starting room.
        @return the room id of the newly generated room.
        """
        if direction not in ["north", "south", "east", "west"]:
            raise ValueError(f"Invalid direction passed. \"{direction}\" is not a cardinal direction.")

        if self.n_rooms == 0:
            # We are generating the first room, which should have room id "room_0".
            if starting_room_id != "room_0":
                raise ValueError(f"Expected first room to have room id \"room_0\", instead got \"{starting_room_id}\".")
            self.rooms[starting_room_id] = self.default_room()
            self.rooms[starting_room_id][direction] = self.Ungenerated
            self.n_rooms = 1
            return starting_room_id

        elif self.rooms[starting_room_id][direction] == self.Ungenerated:
            new_room_id = f"room_{self.n_rooms}"
            self.n_rooms += 1
            self.rooms[starting_room_id][direction] = new_room_id
            new_room = self.default_room()
            match direction:
                case "north":
                    new_room["south"] = starting_room_id
                case "south":
                    new_room["north"] = starting_room_id
                case "east":
                    new_room["west"] = starting_room_id
                case "west":
                    new_room["east"] = starting_room_id
            next_room_direction = self.random_direction()
            while new_room[next_room_direction] == starting_room_id:
                next_room_direction = self.random_direction()
            new_room[next_room_direction] = self.Ungenerated
            self.rooms[new_room_id] = new_room
            return new_room_id
        
        elif self.rooms[starting_room_id][direction] is None:
            print(f"dungeon_generation.py: Dungeon.generate_new_room(\"{starting_room_id}\", \"{direction}\") is trying to create a new room where there should be an impassable wall.")
            raise RuntimeError("The code tried to generate a new room where there should be an impassable wall.")
        
        else:
            print(f"Expected `self.Ungenerated` but got room id {self.rooms[starting_room_id][direction]}.")
            raise RuntimeError("The code tried to generate a new room where there already is one.")
