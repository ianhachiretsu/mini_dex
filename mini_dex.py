import requests
import sys


def main():
    while True:
        try:
            pokemon = input("Enter the name of a Pokémon: ").strip(
            ).lower().replace(".", "").replace(" ", "-")
            name, id, types = check_pokemon_exists(pokemon)
            print(f"Name: {name}")
            print(f"ID: {id}")
            type_names = [t['type']['name'] for t in types]
            print(f"Types: {', '.join(type_names)}")
            break

        except (ValueError, TypeError):
            print("No pokémon found. Check spelling!")
        except requests.RequestException as e:
            print(f"An error occurred: {e}", file=sys.stderr)


def check_pokemon_exists(pokemon_name):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = requests.get(url)

    if response.status_code == 404:
        raise ValueError("Pokémon not found")
    response.raise_for_status()

    pokemon_data = response.json()
    if pokemon_data.get("name") is None:
        raise ValueError("Pokémon not found.")
    return pokemon_data.get("name"), pokemon_data.get("id"), pokemon_data.get("types", [])


if __name__ == "__main__":
    main()
