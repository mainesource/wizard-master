# wizard_master — v1: map + movement
# Start here: build the `rooms` dict (12 rooms, see plan's room->exits table),
# then the game loop. All game files live in this folder.
from rooms import ROOM
            

player_alive: bool = True
player_inventory: list[str] = []
current_room: dict = ROOM['ENTRANCE']

def take_item(item, inv):
    print(f"Taking: {item}")                
    inv.append(item)

def change_description(room, description):
    room['description'] = description


def show_inventory(inv):
    if len(inv) == 0:
        print('*'*20)
        print("You have no items in your bag.")
        print('*'*20)
        print()
    else:
        print('*'*20)
        print(f"You have: ", end='')
        for item in inv:
            print(f"{item} ", end='')
        print()
        print('*'*20)
        print()    

while player_alive:
    if current_room['name'] == "EXIT":
        print()
        print("You Win!")
        break

    print("*" * 20)
    print(current_room['name'])
    print(current_room['description'])
    print(current_room['exits'])
    print("*" * 20)

    print("Enter a command [walk|take|quit|inv]: ")
    command = input()
    
    if command == 'walk':
        print("Which direction to walk [north|south|east|west]? ")
        walk_direction = input()
        walk_direction = walk_direction.title()
        if walk_direction in current_room['exits']:
            dest = ROOM[current_room['exits'][walk_direction]]
            if dest["needs"]["torch"] and 'torch' not in player_inventory:            
                print('*'*20)
                print("It's to dark!")
                print('*'*20)
                continue
            current_room = dest
            print(f"You entered {current_room['name']}")
            if current_room['name'] == 'room_5':
                print('You slipped in a booby trap and died!')
                player_alive = False
            elif current_room['name'] == 'BOSS':
                if "shield" not in player_inventory and "sword" not in player_inventory and "torch" not in player_inventory:
                    print("There's a flash of blinding light. Your Dead!")
                    player_alive = False
                elif "shield" not in player_inventory and "sword" not in player_inventory:
                    print('You walk into the dragons chamber, the light from the torch wakes the dragon. The dragons tail slams the door behind you and bites off you head. You Die!')
                    player_alive = False
                elif "shield" not in player_inventory and "sword" in player_inventory:
                    print('''
                    You dash in and swing the sword, you pierce the side of the dragon. 
                    The Dragon swings it tail and knocks you to the floor. Takes in a deep breath and lets out
                    a breath of flame. You Die!''')
                    player_alive = False
                elif "shield" in player_inventory and "sword" not in player_inventory:
                    print('''
                    You the dragon belts out a breath of fire, you raise your shield and block the flames.
                    But the Dragon uses it\'s tail and swipes the shield away and bites your head off. You Die!''')
                    player_alive = False     
        else:
             print("You can't go in that direction.")
    
    elif command == 'take':        
            if not current_room['items']:
                print("There is nothing to take")
            for item in current_room['items']:                    
                if item == 'torch':
                    print('You take the unlighted torch and lite it. The warmth from the torch brings no comfort.')
                    change_description(current_room, 'You see rooms to the north, west, east, and south.')
                    change_description(ROOM['room_4'],'Theres a shield in the north-west corner of the room.')
                    take_item(item, player_inventory)
                    current_room['items'].remove(item)
                elif item == 'key':
                    print('You burn away the vines that are tangeled around the skeletons hand. The key falls.')
                    change_description(current_room,'The skeletons hand is empty.')
                    take_item(item, player_inventory)
                    current_room['items'].remove(item)
                elif item == 'chest':
                    if 'key' not in player_inventory:
                        print('You need a key to open the chest')
                    else:
                        print('You take the key and on the chest. You find the sword.')
                        change_description(current_room, 'The room has an empty chest.')
                        take_item('sword', player_inventory)
                        current_room['items'].remove(item)
                elif item == 'lever':
                    print('You take the lever and place it in the wall next to the locked door to the north ad it opens.')
                    change_description(current_room, 'The locked door to the north is open.')
                    take_item('lever', player_inventory)
                    current_room['items'].remove(item)
                elif item == 'shield':
                    print('You grab the shield out the corner and place it on your back. Some comfort sets in with a little protection.')
                    change_description(current_room, 'You see rooms in the north, west, and south')
                    take_item('shield', player_inventory)
                    current_room['items'].remove(item)
    
    elif command == 'inv':
        show_inventory(player_inventory)
    
    elif command in ('quit', 'q'):
        break

print("Game Over!")
