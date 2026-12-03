import requests

class APIClient:
    """Base class for API clients. Extend this for each specific API."""

    def __init__(self, base_url: str, default_headers: dict | None = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs):
        url = self._url(path)
        response = self.session.get(url, **kwargs)
        response.raise_for_status()
        return response

    def post(self, path: str, **kwargs):
        url = self._url(path)
        response = self.session.post(url, **kwargs)
        response.raise_for_status()
        return response

    def patch(self, path: str, **kwargs):
        url = self._url(path)
        response = self.session.patch(url, **kwargs)
        response.raise_for_status()
        return response

    def delete(self, path: str, **kwargs):
        url = self._url(path)
        response = self.session.delete(url, **kwargs)
        response.raise_for_status()
        return response


class PokeAPIClient(APIClient):
    """Client for https://pokeapi.co/api/v2"""

    def __init__(self):
        super().__init__(
            "https://pokeapi.co/api/v2",
            default_headers={"Accept": "application/json"},
        )

    def get_pokemon(self, name: str) -> dict:
        """Fetch a single Pokémon by name."""
        response = self.get(f"/pokemon/{name}")
        return response.json()


pokemon = PokeAPIClient().get_pokemon("pikachu")
print(pokemon)