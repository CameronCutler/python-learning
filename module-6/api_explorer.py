import requests


POKEAPI_BASE_URL = "https://pokeapi.co/api/v2/pokemon"


def fetch_pokemon(name: str) -> None:
    """Fetch and print a Pokémon's name, height, weight, and types."""
    url = f"{POKEAPI_BASE_URL}/{name.lower()}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            print(f"Error: Pokémon '{name}' was not found (404).")
            return

        response.raise_for_status()
        pokemon = response.json()

        types = [type_info["type"]["name"] for type_info in pokemon["types"]]

        print(f"Name: {pokemon['name'].title()}")
        print(f"Height: {pokemon['height']}")
        print(f"Weight: {pokemon['weight']}")
        print(f"Types: {', '.join(types)}")
        print()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching Pokémon '{name}': {error}")


if __name__ == "__main__":
    for pokemon_name in ("pikachu", "charizard", "bulbasaur", "pikacu"):
        fetch_pokemon(pokemon_name)
