import requests


def create_auth_headers(api_key, auth_type):
	"""Build request headers for bearer-token or API-key authentication."""
	if auth_type == "bearer":
		return {"Authorization": f"Bearer {api_key}"}
	if auth_type == "api-key":
		return {"X-API-Key": api_key}
	raise ValueError("auth_type must be 'bearer' or 'api-key'")


response = requests.get("https://api.github.com/user")

print(response.json())
print(response.status_code)


response = requests.get("https://api.github.com/users/octocat")
print(response.json())
print(response.status_code)