# Models
class Object:
    def __init__(self, name, description):
        self.name = name
        self.description = description


class World:
    def __init__(self, name: str):
        self.name = name
        self.locations = {}
        self.player = None

    def add_location(self, location):
        self.locations[location.name] = location

    def move_player(self, player, new_location):
        self.locations[player.name].location = new_location


class NPC(Object):
    def __init__(self, name, description, is_friendly, dialogue):
        super().__init__(name, description)
        self.is_friendly = is_friendly
        self.dialogue = dialogue


class Item:
    def __init__(self, name, description, exists, is_takeable: bool, use_description):
        super().__init__(name, description, exists)
        self.is_takeable = is_takeable
        self.use_description = use_description


class Location:
    def __init__(self, name, description):
        self.name = name
        self.description = description


class Room(Location):
    def __init__(self, name, description, exists, items):
        super().__init__(name, description)
        self.exists = exists
        self.items: list[Object] = items


class Player:
    def __init__(self, name: str, description: str, health: int, inventory: list[Object], location: Location):
        self.name: str = name
        self.description: str = description
        self.health: int = health
        self.inventory: list[Object] = inventory


class Parser:
    def parse_command(self, input):
        pass

def move(world, player, new_location):
    world.move_player(player, new_location)

def take(world, item_name):
    pass # Allow the player to take an item from the current location and add it to their inventory.

def look():
    pass # Provide a detailed description of the player's current location, including any items or NPCs present.

def solve():
    pass # Handle puzzle-solving logic based on the player's current location and inventory.

def check_inventory():
    pass # Display the player's current inventory.

def talk():
    pass # Handle player interaction with NPCs based on the player's current location.

commands = {
    "move": move,
    "solve": solve,
    "check_inventory": check_inventory,
    "take": take,
    "look": look,
    "talk": talk,
}

world = World("world")
location = Location("location", "description")
world.add_location(location)

player = Player("player", "description", 100, inventory=[])

while True:
    print("Welcome to the adventure game!\n")

    print("Commands:")
    for command in commands:
        print(f"{command}")

    command = input("Choose a command: > ")

    if command == "quit":
        break

    elif command == "move":
        print("Locations:\n")
        for location in world.locations:
            print(f"{location.name}: {location.description}")

        selected_location = input("Choose a location: > ")

        if selected_location in world.locations:
            move(world, player, selected_location)
        else:
            print("Invalid location")

    elif command == "solve":
        solve()
    elif command == "check_inventory":
        check_inventory()
    elif command == "take":
        take()
    elif command == "look":
        look()
    elif command == "talk":
        talk()

# Features
# - save / load (optional)
# - NPC characters
# - incorporate ASCII chars