"""
Module 6 Project — AI Dashboard  (STARTER)
API Client
============
Centralised functions for all backend communication.

All API calls should go through these functions so that:
    • The Authorization header is added in one place
    • Error handling is consistent
    • The rest of the app stays clean

Functions to implement:
    login(username, password)   → (token: str | None, error: str | None)
    get_tasks(token)            → (tasks: list | None, error: str | None)
    create_task(token, title)   → (task: dict | None, error: str | None)
    update_task(token, task_id) → (task: dict | None, error: str | None)
"""

import requests
import json
from functools import lru_cache

API_BASE = "http://localhost:8000"
OPENAI_API_BASE = "https://api.openai.com/v1"


def clear_task_cache():
    """Clear cached task responses after a create or update operation."""
    get_tasks.cache_clear()


def login(username: str, password: str):
    """
    POST /auth/token using OAuth2 form-encoded credentials.
    Returns (access_token, None) or (None, error_message).
    """
    try:
        response = requests.post(
            API_BASE + "/auth/token",
            data={"username": username, "password": password},
            timeout=10,
        )
        if not response.ok:
            return None, f"Login failed ({response.status_code}): {response.text}"

        data = response.json()
        token = data.get("access_token")
        if not token:
            return None, "Login response did not contain an access_token."
        return token, None
    except requests.ConnectionError:
        return None, "Could not connect to the API at http://localhost:8000."
    except requests.Timeout:
        return None, "The login request timed out."
    except requests.RequestException as exc:
        return None, f"Login request failed: {exc}"


@lru_cache(maxsize=32)
def get_tasks(token: str):
    """
    GET /tasks with Bearer token.
    Returns (list_of_tasks, None) or (None, error_message).

    Results are cached per token. Call clear_task_cache() after task changes.
    """
    try:
        response = requests.get(
            API_BASE + "/tasks",
            headers={"Authorization": f"Bearer {token}"},
            timeout=10,
        )
        if not response.ok:
            return None, f"API error ({response.status_code}): {response.text}"
        return response.json(), None
    except requests.ConnectionError:
        return None, "Could not connect to the API at http://localhost:8000."
    except requests.Timeout:
        return None, "The API request timed out."
    except requests.RequestException as exc:
        return None, f"API request failed: {exc}"


def create_task(token: str, title: str):
    """POST a new task title and return (created_task, error)."""
    try:
        response = requests.post(
            API_BASE + "/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={"title": title},
            timeout=10,
        )
        if not response.ok:
            return None, f"Could not add task ({response.status_code}): {response.text}"

        clear_task_cache()
        return response.json(), None
    except requests.ConnectionError:
        return None, "Could not connect to the API."
    except requests.Timeout:
        return None, "The create-task request timed out."
    except requests.RequestException as exc:
        return None, f"Create-task request failed: {exc}"


def update_task(token: str, task_id: int, completed: bool = True):
    """PATCH a task's completion status and return (updated_task, error)."""
    try:
        response = requests.patch(
            f"{API_BASE}/tasks/{task_id}",
            headers={"Authorization": f"Bearer {token}"},
            json={"completed": completed},
            timeout=10,
        )
        if not response.ok:
            return None, f"Could not update task ({response.status_code}): {response.text}"

        clear_task_cache()
        return response.json(), None
    except requests.ConnectionError:
        return None, "Could not connect to the API."
    except requests.Timeout:
        return None, "The task-update request timed out."
    except requests.RequestException as exc:
        return None, f"Task-update request failed: {exc}"


def chat(api_key: str, prompt: str, model: str = "gpt-4o-mini"):
    """
    Send a prompt to the OpenAI Chat Completions API.
    Returns (response_text, None) or (None, error_message).
    """
    if not api_key:
        return None, "Enter an OpenAI API key in the sidebar."

    try:
        response = requests.post(
            OPENAI_API_BASE + "/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=30,
        )

        if not response.ok:
            return None, f"OpenAI error ({response.status_code}): {response.text}"

        data = response.json()
        reply = data["choices"][0]["message"]["content"]
        return reply, None
    except requests.ConnectionError:
        return None, "Could not connect to the OpenAI API."
    except requests.Timeout:
        return None, "The OpenAI request timed out."
    except requests.RequestException as exc:
        return None, f"OpenAI request failed: {exc}"
    except (KeyError, IndexError, ValueError) as exc:
        return None, f"Unexpected OpenAI response: {exc}"


def chat_stream(api_key: str, prompt: str, model: str = "gpt-4o-mini"):
    """Stream an OpenAI chat response, returning (stream_generator, error)."""
    if not api_key:
        return None, "Enter an OpenAI API key in the sidebar."

    try:
        response = requests.post(
            OPENAI_API_BASE + "/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "stream": True,
            },
            stream=True,
            timeout=30,
        )

        if not response.ok:
            response.close()
            return None, f"OpenAI error ({response.status_code}): {response.text}"

        def chunks():
            """Yield text fragments parsed from the OpenAI streaming response."""
            try:
                for line in response.iter_lines(decode_unicode=True):
                    if isinstance(line, bytes):
                        line = line.decode("utf-8")

                    if not line or not line.startswith("data:"):
                        continue

                    data = line[5:].strip()
                    if data == "[DONE]":
                        break

                    try:
                        payload = json.loads(data)
                        content = payload["choices"][0].get("delta", {}).get("content")
                        if content:
                            yield content
                    except (KeyError, IndexError, ValueError):
                        continue
            finally:
                response.close()

        return chunks(), None
    except requests.ConnectionError:
        return None, "Could not connect to the OpenAI API."
    except requests.Timeout:
        return None, "The OpenAI request timed out."
    except requests.RequestException as exc:
        return None, f"OpenAI request failed: {exc}"