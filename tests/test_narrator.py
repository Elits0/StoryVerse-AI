
from ai.narrator import Narrator
from core.player import Player


player = Player(
    name="Aventurero",
    character_class="Mago"
)

narrator = Narrator()

print("=" * 50)
print("STORYVERSE AI - PRUEBA DE INTELIGENCIA ARTIFICIAL")
print("=" * 50)

response = narrator.generate(
    player.get_status(),
    "Quiero comenzar una aventura mágica"
)

print("\nNARRADOR:\n")
print(response)
