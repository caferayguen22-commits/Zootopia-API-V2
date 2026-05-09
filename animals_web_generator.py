from data_fetcher import fetch_data


def serialize_animal(animal):
    """Baut ein HTML-Karten-Element für ein Tier."""
    name = animal.get('name', 'Unknown Animal')
    characteristics = animal.get('characteristics', {})

    # Details sicher abrufen
    diet = characteristics.get('diet', 'Information not available')
    location = animal.get('locations', ['Unknown'])[0]
    type_animal = characteristics.get('type', 'Unknown')

    # HTML Baustein
    html_card = '<li class="cards__item">\n'
    html_card += f'  <div class="card__title">{name}</div>\n'
    html_card += '  <div class="card__text">\n'
    html_card += f'    <p><strong>Diet:</strong> {diet}</p>\n'
    html_card += f'    <p><strong>Location:</strong> {location}</p>\n'
    html_card += f'    <p><strong>Type:</strong> {type_animal}</p>\n'
    html_card += '  </div>\n'
    html_card += '</li>\n'
    return html_card


def main():
    # Benutzereingabe (Meilenstein 2)
    animal_name = input("Please enter an animal: ")

    # Daten holen
    data = fetch_data(animal_name)

    # HTML Inhalt generieren
    if not data:
        # Fehlermeldung (Meilenstein 3)
        animal_output = f'<h2 style="text-align:center;">The animal "{animal_name}" doesn\'t exist.</h2>'
    else:
        animal_output = ""
        for animal in data:
            animal_output += serialize_animal(animal)

    # Template verarbeiten
    try:
        with open("animals_template.html", "r") as file:
            template_content = file.read()

        # Den Platzhalter im Template mit unseren Tier-Karten ersetzen
        final_html = template_content.replace("__REPLACE_ANIMALS_INFO__", animal_output)

        # Finale Webseite speichern
        with open("animals.html", "w") as file:
            file.write(final_html)

        print(f"Successfully generated 'animals.html' for: {animal_name}")
    except FileNotFoundError:
        print("Error: Could not find 'animals_template.html'.")


if __name__ == "__main__":
    main()