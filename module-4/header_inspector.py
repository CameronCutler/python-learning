import requests
import json

def get_request(url):
    response = requests.get(url)

    print("=" * 40)
    print(f"URL: {url}")

    # Print common HTTP response headers
    print(f"Content-Type: {response.headers.get('content-type', 'Not specified.')}")
    print(f"Content-Length: {response.headers.get('content-length', 'Not specified.')}")
    
    # Caching headers
    print(f"Cache-Control: {response.headers.get('cache-control', 'Not specified.')}")
    print(f"Expires: {response.headers.get('expires', 'Not specified.')}")
    print(f"Last-Modified: {response.headers.get('last-modified', 'Not specified.')}")
    print(f"Date: {response.headers.get('date', 'Not specified.')}")
    
    # Rate limiting headers
    print(f"Retry-After: {response.headers.get('retry-after', 'Not specified.')}")
    print(f"X-RateLimit-Limit: {response.headers.get('x-ratelimit-limit', 'Not specified.')}")
    print(f"X-RateLimit-Remaining: {response.headers.get('x-ratelimit-remaining', 'Not specified.')}")
    print(f"X-RateLimit-Reset: {response.headers.get('x-ratelimit-reset', 'Not specified.')}")

    # Total number of response headers
    print(f"Total Response Headers: {len(response.headers)}")

get_request("https://jsonplaceholder.typicode.com/posts/1")
get_request("https://jsonplaceholder.typicode.com/users/2")
get_request("https://httpbin.org/get")

print("=" * 40)
# Make a POST request with JSON body and custom headers
headers = {
    "Content-Type": "application/json",
    "X-Student-Name": "Cameron Cutler"
}
data = {
    "title": "Lorem ipsum dolor sit amet adespicing elit"
}
response = requests.post("https://httpbin.org/post", headers=headers, json=data)
print(f"URL: https://httpbin.org/post")
print("JSON Response:")
print(response.json())