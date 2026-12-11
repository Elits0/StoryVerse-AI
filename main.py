
from core.game_engine import GameEngine
from core.player import CLASSES


def main():

    game = GameEngine()

    print("=" * 45)
    print("          STORYVERSE AI - V0.1")
    print("      Tu voz. Tus decisiones. Tu universo.")
    print("=" * 45)

    name = input("\nNombre de tu personaje: ").strip()

    if not name:
        name = "Aventurero"

    classes = list(CLASSES.keys())

    print("\nSelecciona tu clase:")

    for index, character_class in enumerate(classes, 1):
        print(f"{index}. {character_class}")

    while True:
        try:
            choice = int(input("\nSelecciona: "))

            if 1 <= choice <= len(classes):
                break

            print("Selecciona una opción válida.")

        except ValueError:
            print("Introduce un número.")

    game.create_player(name, classes[choice - 1])

    print(f"\n¡Bienvenido a StoryVerse, {name}!")

    while True:

        print("\n========== MENÚ ==========")
        print("1. Ver personaje")
        print("2. Explorar mundo")
        print("3. Completar misión de prueba")
        print("4. Ver inventario")
        print("5. Salir")

        option = input("\nSelecciona: ")

        if option == "1":

            status = game.get_player_status()

            for key, value in status.items():
                print(f"{key}: {value}")

        elif option == "2":

            locations = game.get_available_locations()

            print("\nDestinos disponibles:")

            for i, location in enumerate(locations, 1):
                print(f"{i}. {location}")

            try:
                destination = int(input("Destino: "))

                if 1 <= destination <= len(locations):
                    print(game.move(locations[destination - 1]))
                else:
                    print("Destino no válido.")

            except ValueError:
                print("Introduce un número.")

        elif option == "3":

            print(game.complete_quest(
                xp=100,
                gold=50,
                item="Cristal mágico"
            ))

        elif option == "4":

            inventory = game.player.inventory

            if not inventory:
                print("Tu inventario está vacío.")
            else:
                for item in inventory:
                    print(f"- {item}")

        elif option == "5":

            print("¡Hasta la próxima aventura!")
            break

        else:

            print("Opción no válida.")


if __name__ == "__main__":
    main()
