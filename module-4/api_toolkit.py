"""
Exercise: Build Your API Testing Toolkit (Python portion)
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise
Estimated time: 40 minutes

Objective: Build a reusable API client class following the base class + subclass pattern.
"""

from typing import Optional

import requests


# ============================================================
# TODO: Implement the APIClient base class
# It should:
# - Accept base_url and optional default_headers in __init__
# - Use requests.Session() for connection reuse
# - Have get(), post(), patch(), delete() methods
# - Each method should prepend base_url to the path
# - Each method should call response.raise_for_status()
# ============================================================
class APIClient:
    """Base class for API clients. Extend this for each specific API."""

    def __init__(self, base_url: str, default_headers: Optional[dict] = None):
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


# ============================================================
# TODO: Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            default_headers={"Accept": "application/json"},
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        response = self.get(f"/users/{user_id}")
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        response = self.get("/posts", params={"userId": user_id})
        return response.json()  

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post dict."""
        response = self.post(
            "/posts",
            json={"userId": user_id, "title": title, "body": body}
        )
        return response.json()

    def search_posts(self, query: str) -> list:
        """
        Client-side filter: fetch all posts and return those whose title
        contains `query` (case-insensitive).
        """
        response = self.get("/posts")
        all_posts = response.json()
        return [post for post in all_posts if query.lower() in post["title"].lower()]


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # TODO: Get user 5's profile and print name, email, city
    print("1. User 5 profile:")
    user = client.get_user(5)
    print(f"   Name:  {user['name']}")
    print(f"   Email: {user['email']}")
    print(f"   City:  {user['address']['city']}")

    # TODO: Get user 5's posts and print count + first title
    print("\n2. User 5's posts:")
    posts = client.get_user_posts(5)
    print(f"   Count: {len(posts)}")
    if posts:
        print(f"   First title: {posts[0]['title']}")

    # TODO: Create a post and print its id and title
    print("\n3. Create a new post:")
    new_post = client.create_post(5, "My New Post", "This is the body of my new post.")
    print(f"   ID:    {new_post['id']}")
    print(f"   Title: {new_post['title']}") 


    # TODO: Search posts for keyword "qui" and print count + first 3 titles
    print("\n4. Search posts for 'qui':")
    search_results = client.search_posts("qui")
    print(f"   Count: {len(search_results)}")
    for i, post in enumerate(search_results[:3], start=1):
        print(f"   {i}. {post['title']}") 

    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...