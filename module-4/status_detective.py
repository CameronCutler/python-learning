import requests


def status_report(method, url, **kwargs):
    """Make a request and return a one-line status report.

    Extra keyword arguments, such as json=..., are passed to requests.
    """
    kwargs.setdefault("timeout", 10)
    try:
        response = requests.request(method, url, **kwargs)
    except requests.RequestException as error:
        return f"{method} {url}  Status: none  Description: Request failed — {type(error).__name__}"

    code = response.status_code
    if 200 <= code < 300:
        category = "Success"
    elif 400 <= code < 500:
        category = "Client Error"
    elif 500 <= code < 600:
        category = "Server Error"
    else:
        category = "Other"

    if code == 200:
        description = "Request succeeded — resource returned"
    elif code == 201:
        description = "Resource created"
    elif code == 204:
        description = "Request succeeded — no content returned"
    elif code == 400:
        description = "Bad request — the server could not understand it"
    elif code == 401:
        description = "Unauthorized — authentication required"
    elif code == 403:
        description = "Forbidden — not allowed to access this resource"
    elif code == 404:
        description = "Not found — the resource does not exist"
    elif code == 500:
        description = "Internal server error — the server failed"
    else:
        description = "Unexpected response"

    return f"{method} {url}  Status: {code} ({category})  Description: {description}"


# 1. GET /posts/1
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 200:
    description = "Request succeeded — resource returned"
else:
    description = "Unexpected response"
print("GET /posts/1  Status:", code, "(" + category + ")  Description:", description)

# 2. GET /posts/99999
response = requests.get("https://jsonplaceholder.typicode.com/posts/99999")
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 404:
    description = "Resource not found — no post with that ID"
else:
    description = "Unexpected response"
print("GET /posts/99999  Status:", code, "(" + category + ")  Description:", description)

# 3. POST /posts
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "My New Post", "body": "This is the body of my new post.", "userId": 1},
)
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 201:
    description = "Resource created — new post returned"
else:
    description = "Unexpected response"
print("POST /posts  Status:", code, "(" + category + ")  Description:", description)

# 4. DELETE /posts/1
response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 200:
    description = "Request succeeded — post deleted"
else:
    description = "Unexpected response"
print("DELETE /posts/1  Status:", code, "(" + category + ")  Description:", description)

# 5. GET /invalidendpoint
response = requests.get("https://jsonplaceholder.typicode.com/invalidendpoint")
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 404:
    description = "Not found — the endpoint does not exist"
else:
    description = "Unexpected response"
print("GET /invalidendpoint  Status:", code, "(" + category + ")  Description:", description)

# 6. GET /users/1/todos
response = requests.get("https://jsonplaceholder.typicode.com/users/1/todos")
code = response.status_code
if 200 <= code < 300:
    category = "Success"
elif 400 <= code < 500:
    category = "Client Error"
elif 500 <= code < 600:
    category = "Server Error"
else:
    category = "Other"
if code == 200:
    description = "Request succeeded — todos for user 1 returned"
else:
    description = "Unexpected response"
print("GET /users/1/todos  Status:", code, "(" + category + ")  Description:", description)
