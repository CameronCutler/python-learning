import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ENDPOINT = "https://api.github.com/search/repositories"


def main() -> None:
    params = {
        "q": "org:google",
        "sort": "stars",
        "order": "desc",
        "per_page": 3,
    }
    url = f"{ENDPOINT}?{urlencode(params)}"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "doc-scavenger-script",
    }

    request = Request(url, headers=headers)
    with urlopen(request) as response:
        data = json.load(response)
        remaining = response.headers.get("X-RateLimit-Remaining")

    for repo in data["items"]:
        print(f"Name: {repo['name']}")
        print(f"Description: {repo['description'] or 'No description'}")
        print(f"Stars: {repo['stargazers_count']}")
        print(f"Primary language: {repo['language'] or 'None'}")
        print()

    print(f"Remaining rate limit: {remaining if remaining is not None else 'Unavailable'}")


if __name__ == "__main__":
    main()
