import requests
import os
from dotenv import load_dotenv

# 1. Variablen aus der .env Datei laden
load_dotenv()

# 2. Den API-Key EINMALIG am Anfang laden (Shovals Punkt 2: Effizienz)
API_KEY = os.getenv("key")
API_URL = 'https://api.api-ninjas.com/v1/animals?name='

def fetch_data(animal_name):
    """
    Ruft Tierdaten von der API-Ninjas ab.
    Gibt eine Liste von Dictionaries zurück oder eine leere Liste bei Fehlern.
    """
    # Wir nutzen hier die globale Variable API_KEY
    url = f"{API_URL}{animal_name}"
    headers = {'X-Api-Key': API_KEY}

    try:
        response = requests.get(url, headers=headers)
        return handle_response(response) # Shovals Punkt 3: Hilfsfunktion nutzen
    except Exception as e:
        print(f"Verbindungsfehler: {e}")
        return []

def handle_response(response):
    """
    Hilfsfunktion zur Verarbeitung der API-Antwort (Shovals Punkt 3: Lesbarkeit).
    """
    if response.status_code == 200:
        return response.json()
    
    print(f"API Fehler: {response.status_code}")
    return []