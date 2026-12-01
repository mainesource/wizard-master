# wizard_master — v1: map + movement
# Start here: build the `rooms` dict (12 rooms, see plan's room->exits table),
# then the game loop. All game files live in this folder.

rooms = [
    {
    'name': 'ENTRANCE',
    'exits' : {'N': 'room_8'},
    },
    {
    'name': 'room_1',
    'exits' : [{'E': 'room_2'}, {'S': 'room_4'}],
    },
    {
    'name': 'room_2',
    'exits' : [{'N': 'BOSS'}, {'E', 'room_3'}, {'W': 'room_1'}, {'S', 'room_5'}],
    },
    {
    'name': 'room_3',
    'exits' : [{'W': 'room_2'},{'S': 'room_6'}],
    },
    {
    'name': 'ENTRANCE',
    'exits' : {'N': 'room_8'},
    },

]

player_alive = 1
current_room = rooms[0]

print(f"Current room: {current_room['name']}")
print(f"Exits: {rooms[0]['exits']}")