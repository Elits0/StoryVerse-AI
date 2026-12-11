
from dataclasses import dataclass, field


CLASSES = {
    "Guerrero": {
        "health": 100,
        "strength": 90,
        "magic": 25,
        "intelligence": 40
    },
    "Mago": {
        "health": 65,
        "strength": 40,
        "magic": 100,
        "intelligence": 90
    },
    "Explorador": {
        "health": 80,
        "strength": 75,
        "magic": 40,
        "intelligence": 75
    },
    "Alquimista": {
        "health": 75,
        "strength": 45,
        "magic": 80,
        "intelligence": 100
    }
}


@dataclass
class Player:
    name: str
    character_class: str
    level: int = 1
    xp: int = 0
    gold: int = 100
    location: str = "Reino Central"
    inventory: list = field(default_factory=list)

    def __post_init__(self):
        if self.character_class not in CLASSES:
            raise ValueError("Clase de personaje no válida")

        stats = CLASSES[self.character_class]

        self.max_health = stats["health"]
        self.health = self.max_health
        self.strength = stats["strength"]
        self.magic = stats["magic"]
        self.intelligence = stats["intelligence"]

    def gain_xp(self, amount):
        if amount < 0:
            raise ValueError("La experiencia no puede ser negativa")

        self.xp += amount

        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level_up()

    def level_up(self):
        self.level += 1
        self.max_health += 10
        self.health = self.max_health
        self.strength += 5
        self.magic += 5
        self.intelligence += 5

        print(f"¡Has alcanzado el nivel {self.level}!")

    def take_damage(self, amount):
        self.health = max(0, self.health - max(0, amount))

    def heal(self, amount):
        self.health = min(
            self.max_health,
            self.health + max(0, amount)
        )

    def add_item(self, item):
        self.inventory.append(item)

    def is_alive(self):
        return self.health > 0

    def get_status(self):
        return {
            "name": self.name,
            "class": self.character_class,
            "level": self.level,
            "xp": self.xp,
            "health": self.health,
            "max_health": self.max_health,
            "strength": self.strength,
            "magic": self.magic,
            "intelligence": self.intelligence,
            "gold": self.gold,
            "location": self.location,
            "inventory": self.inventory.copy()
        }
