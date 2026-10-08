import requests
import json

def print_request_details(request):
    print(f"Request Method: {request.method}")
    print(f"Request URL: {request.url}")
    print(f"\nRequest Headers:")
    for key, value in request.headers.items():
        print(f"  {key}: {value}")
    if request.body:
        print(f"\nRequest Body:")
        print(json.dumps(json.loads(request.body), indent=2))

def print_response_details(response):
    print(f"Status: {response.status_code} {response.reason}")
    print(f"\nResponse Headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}")
    print(f"\nResponse Body:")
    print(json.dumps(response.json(), indent=2))
    print(f"Total time: {response.elapsed.total_seconds():.3f} seconds")
    print(f"That's {response.elapsed.total_seconds() * 1000:.0f} milliseconds")
    print("="*30)

print("="*30)
# Get Request and Response Details
get_response = requests.get(
    "https://jsonplaceholder.typicode.com/users/1",
    headers={"X-Custom-Header": "learning-apis"}
)
print_request_details(get_response.request)
print_response_details(get_response)

# Post Request and Response Details
post_response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json={"title": "Lifecycle Demo", "body": "Testing the full cycle", "userId": 1},
    headers={"X-Custom-Header": "learning-apis"}
)
print_request_details(post_response.request)
print_response_details(post_response)

# Patch Request and Response Details
patch_response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json={"title": "Updated Lifecycle Demo"},
    headers={"X-Custom-Header": "learning-apis"}
)
print_request_details(patch_response.request)
print_response_details(patch_response)
