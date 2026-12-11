
import os
import requests

from dotenv import load_dotenv

load_dotenv()


class Narrator:

    def __init__(self):

        self.url = os.getenv("BACKEND_URL")
        self.token = os.getenv("BACKEND_TOKEN")

        if not self.url or not self.token:
            raise ValueError(
                "Faltan las credenciales del backend en .env"
            )

    def generate(self, player, action):

        payload = {
            "token": self.token,
            "action": "narrate",
            "player": player,
            "player_action": action
        }

        try:

            response = requests.post(
                self.url,
                json=payload,
                timeout=90
            )

            response.raise_for_status()

            data = response.json()

            if data.get("success"):

                return data["narrative"]

            return (
                "Error del narrador: "
                + str(data.get("error", "Error desconocido"))
            )

        except requests.exceptions.Timeout:

            return "El narrador está tardando demasiado."

        except requests.exceptions.RequestException:

            return "No se pudo conectar con el servidor."

        except ValueError:

            return "El servidor devolvió una respuesta inválida."
