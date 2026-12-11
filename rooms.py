ROOM = {
    'ENTRANCE': {
        "name": "ENTRANCE",
        "description": "You see the entrance of the dungeon",
        "exits": {
            "North": "room_8"
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
    'room_1': {
        "name": "room_1",
        "description": "#FILL IN DESCRIPTION",
        "exits": {
            "East": "room_2",
            "South": "room_4",
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
    'room_2': {
        "name": "room_2",
        "description": "#FILL IN DESCRIPTION",
        "exits": {
            "North": "BOSS",
            "East": "room_3",
            "West": "room_1",
            "South": "room_5",
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
    'room_3': {
        "name": "room_3",
        "description": "Sitting on the north wall is a chest",
        "exits": {
            "West": "room_2",
            "South": "room_6",
        },
        "needs": {
            "torch": False
        },
        "items": ['chest'],
    },
    'room_4': {
        "name": "room_4",
        "description": "The room is dimly lite, can barely see doors to the north and east.",
        "exits": {
            "North": "room_1",
            "East": "room_5",
            "South": "room_7",
        },
        "needs": {
            "torch": False
        },
        "items": ['shield'],
    },
    'room_5': {
        "name": "room_5",
        "description": "#FILL IN DESCRIPTION",
        "exits": {
            "North": "room_2",
            "East": "room_6",
            "West": "room_4",
            "South": "room_8",
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
    'room_6': {
        "name": "room_6",
        "description": "You see doors to the north, west, south. To the east, against the wall, is a skeleton holding a key all wrapped in vines.",
        "exits": {
            "North": "room_3",
            "West": "room_5",
            "South": "room_9",
        },
        "needs": {
            "torch": True
        },
        "items": ['key'],
    },
    'room_7': {
        "name": "room_7",
        "description": "Theres a lever laying in the south-west wall.",
        "exits": {
            "North": "room_4",
            "East": "room_8",
        },
        "needs": {
            "torch": False
        },
        "items": ['lever'],
    },
    'room_8': {
        "name": "room_8",
        "description": "2 torchs on the wall one is lit, four doors in the room. ",
        "exits": {
            "North": "room_5",
            "East": "room_9",
            "West": "room_7",
            "South": "ENTRANCE",
        },
        "needs": {
            "torch": False
        },
        "items": ['torch'],
    },
    'room_9': {
        "name": "room_9",
        "description": "This room is pretty empty has doors going 1 North, 1 West.",
        "exits": {
            "North": "room_6",
            "West": "room_8",
        },
        "needs": {
            "torch": True,
        },
        "items": [None],
    },
    'BOSS': {
        "name": "BOSS",
        "description": "#FILL IN DESCRIPTION",
        "exits": {
            "East": "EXIT",
            "South": "room_2",
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
    'EXIT': {
        "name": "EXIT",
        "description": "#FILL IN DESCRIPTION",
        "exits": {
            "West": "BOSS",
        },
        "needs": {
            "torch": False
        },
        "items": [None],
    },
}
