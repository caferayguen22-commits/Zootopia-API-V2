import requests
import os
from dotenv import load_dotenv

# Lädt die Variablen aus der .env Datei
load_dotenv()


def fetch_data(animal_name):
    """
    Ruft Tierdaten von der API-Ninjas ab.
    Gibt eine Liste von Dictionaries zurück oder eine leere Liste bei Fehlern.
    """
    api_key = os.getenv("key")
    api_url = f'https://api.api-ninjas.com/v1/animals?name={animal_name}'
    headers = {'X-Api-Key': api_key}

    try:
        response = requests.get(api_url, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"API Fehler: {response.status_code}")
            return []
    except Exception as e:
        print(f"Verbindungsfehler: {e}")
        return []