import requests
from typing import Optional

class APIClient:
    """ Common HTTP behavior shared by API-specific clients."""
    def __init__(self, base_url: str, default_headers: Optional[dict] = None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update(default_headers or {})

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = self._url(path)
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        return response
    def get(self, path: str, **kwargs):
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self._request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs):
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs):
        return self._request("DELETE", path, **kwargs)


class TodoClient(APIClient):
    def __init__(self, base_url: str, default_headers: Optional[dict] = None):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            default_headers={"Accept": "application/json"},
        )

    def get_user_todos(self, user_id: int) -> list[dict]:
        response = self.get("/todos", params={"userId": user_id})
        return response.json()

    def find_incomplete_todos(self, user_id: int) -> list[dict]:
        todos = self.get_user_todos(user_id)
        return [todo for todo in todos if not todo["completed"]]

    
api = APIClient("https://jsonplaceholder.typicode.com")
response = api.get("/users/1")
user = response.json()
print(response.status_code)
print(user["name"])   

todo_client = TodoClient("https://jsonplaceholder.typicode.com")
incomplete_todos = todo_client.find_incomplete_todos(user_id=1)
print(incomplete_todos)