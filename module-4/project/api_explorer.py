"""API Explorer: makes calls to PokeAPI and JSONPlaceholder using classes."""

import requests


class APIClient:
    """Base client that performs requests, prints details, and handles errors."""

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method, path, summarizer=None, **kwargs):
        url = f"{self.base_url}{path}"
        print("=" * 70)
        try:
            response = self.session.request(
                method, url, timeout=self.timeout, **kwargs
            )
        except requests.exceptions.ConnectionError:
            print(f"{method} {url}\n  ERROR: connection failed")
            return None
        except requests.exceptions.Timeout:
            print(f"{method} {url}\n  ERROR: request timed out")
            return None
        except requests.exceptions.RequestException as exc:
            print(f"{method} {url}\n  ERROR: {exc}")
            return None

        print(f"{method} {response.request.url}")
        print(f"Status: {response.status_code} {response.reason}")
        print(f"Content-Type: {response.headers.get('Content-Type')}")
        for header in ("Content-Length", "Cache-Control", "Date"):
            if header in response.headers:
                print(f"{header}: {response.headers[header]}")

        if not response.ok:
            print("  Request failed; no data to summarize.")
            return response

        try:
            data = response.json()
        except ValueError:
            print("  Response was not valid JSON.")
            return response

        if summarizer:
            summarizer(data)
        return response


class JSONPlaceholderClient(APIClient):
    def __init__(self):
        super().__init__("https://jsonplaceholder.typicode.com")

    def list_users(self):
        def summary(data):
            print(f"Summary: {len(data)} users")
            for u in data[:5]:
                print(f"  - {u['id']}: {u['name']} ({u['email']})")
        return self.request("GET", "/users", summary)

    def get_user(self, user_id):
        def summary(u):
            print(f"Summary: {u['name']} | {u['email']} | {u['company']['name']}"
                  f" | {u['address']['city']}")
        return self.request("GET", f"/users/{user_id}", summary)

    def posts_by_user_query(self, user_id):
        def summary(data):
            print(f"Summary: {len(data)} posts by user {user_id}")
            for p in data[:3]:
                print(f"  - {p['id']}: {p['title']}")
        return self.request("GET", "/posts", summary, params={"userId": user_id})

    def user_posts_nested(self, user_id):
        def summary(data):
            print(f"Summary: {len(data)} posts for user {user_id}")
            for p in data[:3]:
                print(f"  - {p['id']}: {p['title']}")
        return self.request("GET", f"/users/{user_id}/posts", summary)

    def create_post(self, title, body, user_id):
        def summary(p):
            print(f"Summary: created post id={p.get('id')} title='{p.get('title')}'")
        return self.request(
            "POST", "/posts", summary,
            json={"title": title, "body": body, "userId": user_id},
        )

    def delete_post(self, post_id):
        def summary(data):
            print(f"Summary: post {post_id} deleted (response body: {data})")
        return self.request("DELETE", f"/posts/{post_id}", summary)


class PokeAPIClient(APIClient):
    def __init__(self):
        super().__init__("https://pokeapi.co/api/v2")

    def list_pokemon(self, limit=5):
        def summary(data):
            print(f"Summary: {data['count']} total Pokemon; first {limit}:")
            for p in data["results"]:
                print(f"  - {p['name']}")
        return self.request("GET", "/pokemon", summary, params={"limit": limit})

    def get_pokemon(self, name):
        def summary(p):
            types = ", ".join(t["type"]["name"] for t in p["types"])
            abilities = ", ".join(a["ability"]["name"] for a in p["abilities"])
            print(f"Summary: {p['name']} (#{p['id']}) | types: {types} | "
                  f"height: {p['height']} | weight: {p['weight']} | "
                  f"abilities: {abilities}")
        return self.request("GET", f"/pokemon/{name}", summary)

    def get_pokemon_type(self, type_name):
        def summary(data):
            pokemon = data["pokemon"]
            print(f"Summary: {len(pokemon)} Pokemon have the {type_name} type")
            for entry in pokemon[:5]:
                print(f"  - {entry['pokemon']['name']}")
        return self.request("GET", f"/type/{type_name}", summary)

    def get_ability(self, ability_name):
        def summary(data):
            english_names = [
                entry["name"]
                for entry in data["names"]
                if entry["language"]["name"] == "en"
            ]
            display_name = english_names[0] if english_names else data["name"]
            print(f"Summary: ability '{display_name}' (#{data['id']}) | "
                  f"pokemon: {len(data['pokemon'])}")
        return self.request("GET", f"/ability/{ability_name}", summary)


def main():
    blog = JSONPlaceholderClient()
    poke = PokeAPIClient()

    blog.list_users()                                   # collection
    blog.get_user(1)                                    # specific resource
    blog.posts_by_user_query(3)                         # query parameters
    blog.user_posts_nested(1)                           # nested resource
    blog.create_post("Hello", "API explorer test", 1)   # POST
    blog.delete_post(1)                                 # DELETE
    poke.list_pokemon(5)                                # collection + query
    poke.get_pokemon("charizard")                       # specific resource
    poke.get_pokemon_type("fire")                       # type collection
    poke.get_ability("blaze")                           # specific ability
    poke.get_pokemon("not-a-pokemon")                   # 404 handling
    blog.get_user(9999)                                 # 404 handling


if __name__ == "__main__":
    main()
