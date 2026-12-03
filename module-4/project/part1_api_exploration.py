"""
Module 4 Project — Part 1: API Exploration
Explore 3 public APIs and document what you find.

Instructions:
- Fill in each TODO section
- Run the script to verify your code works
- Document your findings in comments and print statements
"""

import requests

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
    "restcountries": "https://restcountries.com/v3.1",
}

# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")

    # 1: GET all users
    # Endpoint: GET /users
    # Print each user's name and email
    # Expected: 200 OK, list of 10 users
    print("1: GET all users")
    response = requests.get(f"{BASE_URLS['jsonplaceholder']}/users")    
    users = response.json()
    for user in users:
        print(f"Name: {user['name']}, Email: {user['email']}")

    # 2: GET posts by a specific user
    # Endpoint: GET /posts?userId=<number>
    # Print the count and first post title
    print()
    print("2: GET posts by a specific user")
    response = requests.get(
        f"{BASE_URLS['jsonplaceholder']}/posts",
        params={"userId": 3}
    )
    posts = response.json()
    print(f"Count: {len(posts)}")
    for post in posts:
        
        print(f"Title: {post["title"]}")

    # 3: POST a new post
    # Endpoint: POST /posts
    # Body: {"title": "...", "body": "...", "userId": 1}
    # Print the status code and returned id
    print()
    print("3: POST a new post")
    body = {
        "title": "My Test Post",
        "body": "Hello from requests!",
        "userId": 1,
    }
    response = requests.post(
        f"{BASE_URLS['jsonplaceholder']}/posts",
        json=body
    )
    print(f"Status Code: {response.status_code}")
    print(f"Returned Post ID: {response.json()["id"]}")


# ============================================================
# API 2: PokeAPI
# Documentation: https://pokeapi.co/docs/v2
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")

    # TODO 4: GET a specific Pokémon (try ID 1 = Bulbasaur, or 25 = Pikachu)
    # Endpoint: GET /pokemon/<id>
    # Print: name, height, weight, list of abilities
    print("4: GET a specific Pokémon")
    response = requests.get(f"{BASE_URLS['pokeapi']}/pokemon/6")
    pokemon = response.json()
    print(f"Name: {pokemon['name']}, Height: {pokemon['height']}, Weight: {pokemon['weight']}")
    abilities = [ability['ability']['name'] for ability in pokemon['abilities']]
    print(f"Abilities: {abilities}")


    # TODO 5: Follow the first type URL from the Pokémon response
    # The URL is at pokemon["types"][0]["type"]["url"]
    # Print: type name, first 5 Pokémon of that type

    # TODO 6: Document the response structure in a comment below:
    # Top-level keys in the /pokemon response:
    # ...


# ============================================================
# API 3: REST Countries
# Documentation: https://restcountries.com/#endpoints
# ============================================================

def explore_restcountries():
    print("\n=== API 3: REST Countries ===")

    # TODO 7: GET a country by name (try "Japan" or any country you like)
    # Endpoint: GET /name/<country_name>
    # Print: official name, capital, population, region

    # TODO 8: GET all countries in a region (try "Europe" or "Asia")
    # Endpoint: GET /region/<region_name>
    # Print: count, first 10 country names alphabetically

    # TODO 9: Handle an error
    # Try a country name that doesn't exist
    # Handle the response gracefully (don't crash)


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    # explore_jsonplaceholder()
    explore_pokeapi()
    # explore_restcountries()
    print("\n=== Exploration complete! ===")