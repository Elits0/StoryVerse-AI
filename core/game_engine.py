
from core.player import Player
from core.world import WORLD, travel


class GameEngine:

    def __init__(self):
        self.player = None
        self.history = []

    def create_player(self, name, character_class):

        self.player = Player(
            name=name,
            character_class=character_class
        )

        return self.player.get_status()

    def move(self, destination):

        message = travel(self.player, destination)

        self.history.append(message)

        return message

    def get_available_locations(self):

        location = self.player.location

        return WORLD[location]["connections"]

    def get_player_status(self):

        return self.player.get_status()

    def complete_quest(self, xp, gold, item=None):

        self.player.gain_xp(xp)
        self.player.gold += gold

        if item:
            self.player.add_item(item)

        return "¡Misión completada!"
