WORLD = {
    "Reino Central": {
        "description": "Un reino lleno de comerciantes y misterios.",
        "connections": [
            "Bosque Encantado",
            "Biblioteca Infinita"
        ],
        "required_level": 1
    },
    "Bosque Encantado": {
        "description": "Un bosque mágico con criaturas fantásticas.",
        "connections": [
            "Reino Central",
            "Montañas Perdidas"
        ],
        "required_level": 1
    },
    "Biblioteca Infinita": {
        "description": "Una biblioteca de universos literarios.",
        "connections": [
            "Reino Central",
            "Valle del Dragón"
        ],
        "required_level": 1
    },
    "Montañas Perdidas": {
        "description": "Montañas que esconden antiguos tesoros.",
        "connections": [
            "Bosque Encantado",
            "Valle del Dragón"
        ],
        "required_level": 2
    },
    "Valle del Dragón": {
        "description": "Una región protegida por dragones ancestrales.",
        "connections": [
            "Montañas Perdidas",
            "Biblioteca Infinita"
        ],
        "required_level": 3
    }
}


def get_location(name):
    return WORLD.get(name)


def travel(player, destination):
    current = WORLD[player.location]

    if destination not in current["connections"]:
        return "No puedes viajar directamente a ese lugar."

    target = WORLD[destination]

    if player.level < target["required_level"]:
        return f"Necesitas alcanzar el nivel {target['required_level']}."

    player.location = destination

    return (
        f"Has llegado a {destination}.\n"
        f"{target['description']}"
    )
