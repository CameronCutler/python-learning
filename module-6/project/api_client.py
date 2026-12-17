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

import os
import json
import requests
from openai import APIConnectionError, APITimeoutError, APIStatusError, OpenAI, OpenAIError
from functools import lru_cache

API_BASE = "http://localhost:8000"
PERPLEXITY_API_BASE = "https://api.perplexity.ai/orchestrator/v1"
PERPLEXITY_MODELS_URL = PERPLEXITY_API_BASE + "/models"


def resolve_perplexity_api_key(api_key: str | None = None):
    """Prefer the environment key, with a Streamlit session key as a fallback."""
    return os.getenv("PERPLEXITY_API_KEY") or api_key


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


def _build_chat_messages(prompt: str, system_prompt: str, history=None):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    for message in history or []:
        role = message.get("role")
        content = message.get("content")
        if role in ("user", "assistant") and isinstance(content, str):
            messages.append({"role": role, "content": content})
    messages.append({"role": "user", "content": prompt})
    return messages


def chat(api_key: str | None, prompt: str, model: str, system_prompt: str = "You are a helpful AI assistant.", history=None):
    """Send one full-state Chat Completions request through the Orchestrator."""
    api_key = resolve_perplexity_api_key(api_key)
    if not api_key:
        return None, "Set the PERPLEXITY_API_KEY environment variable or enter a key in AI settings."

    try:
        client = OpenAI(api_key=api_key, base_url=PERPLEXITY_API_BASE)
        response = client.chat.completions.create(
            model=model,
            messages=_build_chat_messages(prompt, system_prompt, history),
            max_completion_tokens=2048,
        )
        reply = response.choices[0].message.content
        if not reply:
            return None, "The Orchestrator returned an empty response."
        return reply, None
    except APIStatusError as exc:
        if exc.status_code == 429:
            return None, "Orchestrator rate limit or model overload (429). Retry after the Retry-After interval."
        if exc.status_code == 401:
            return None, "Orchestrator authentication failed (401). Check the API key."
        if exc.status_code == 402:
            return None, "The selected model requires a higher usage tier (402)."
        if exc.status_code == 403:
            return None, "The organization or key cannot access the selected model (403)."
        if exc.status_code == 404:
            return None, "The selected model is unavailable in this key's catalog (404)."
        return None, f"Orchestrator error ({exc.status_code})."
    except APITimeoutError:
        return None, "The Orchestrator request timed out."
    except APIConnectionError:
        return None, "Could not connect to the Perplexity Orchestrator API."
    except (OpenAIError, KeyError, IndexError, ValueError) as exc:
        return None, f"Orchestrator request failed: {exc}"


def chat_stream(api_key: str | None, prompt: str, model: str, system_prompt: str = "You are a helpful AI assistant.", history=None):
    """Stream a Chat Completions response, returning (stream_generator, error)."""
    api_key = resolve_perplexity_api_key(api_key)
    if not api_key:
        return None, "Set the PERPLEXITY_API_KEY environment variable or enter a key in AI settings."

    try:
        client = OpenAI(api_key=api_key, base_url=PERPLEXITY_API_BASE)
        stream = client.chat.completions.create(
            model=model,
            messages=_build_chat_messages(prompt, system_prompt, history),
            max_completion_tokens=2048,
            stream=True,
            stream_options={"include_usage": True},
        )

        def chunks():
            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        return chunks(), None
    except APIStatusError as exc:
        if exc.status_code == 429:
            return None, "Orchestrator rate limit or model overload (429). Retry after the Retry-After interval."
        if exc.status_code == 401:
            return None, "Orchestrator authentication failed (401). Check the API key."
        if exc.status_code == 402:
            return None, "The selected model requires a higher usage tier (402)."
        if exc.status_code == 403:
            return None, "The organization or key cannot access the selected model (403)."
        if exc.status_code == 404:
            return None, "The selected model is unavailable in this key's catalog (404)."
        return None, f"Orchestrator error ({exc.status_code})."
    except APITimeoutError:
        return None, "The Orchestrator request timed out."
    except APIConnectionError:
        return None, "Could not connect to the Perplexity Orchestrator API."
    except (OpenAIError, KeyError, IndexError, ValueError) as exc:
        return None, f"Orchestrator request failed: {exc}"


def get_orchestrator_text_models(api_key: str):
    """List text-generation model IDs available to the supplied API key."""
    if not api_key:
        return [], "Set the PERPLEXITY_API_KEY environment variable or enter a key in AI settings."

    try:
        response = requests.get(
            PERPLEXITY_MODELS_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=10,
        )
        if not response.ok:
            return [], f"Orchestrator model catalog error ({response.status_code})."

        data = response.json()
        model_ids = [
            item["id"]
            for item in data.get("data", [])
            if isinstance(item, dict) and item.get("id")
        ]
        non_text_markers = (
            "image", "video", "embed", "embedding", "tts", "audio",
            "moderation", "rerank", "speech",
        )
        text_models = [
            model_id
            for model_id in model_ids
            if not any(marker in model_id.lower() for marker in non_text_markers)
        ]
        if not text_models:
            return [], "The API key's catalog has no text-generation models."
        return text_models, None
    except requests.ConnectionError:
        return [], "Could not connect to the Perplexity Orchestrator API."
    except requests.Timeout:
        return [], "The model-catalog request timed out."
    except requests.RequestException as exc:
        return [], f"Model-catalog request failed: {exc}"
    except (KeyError, IndexError, ValueError) as exc:
        return [], f"Unexpected model-catalog response: {exc}"