import requests
import json

# 1. CREATE
response = requests.post(
    "https://jsonplaceholder.typicode.com/todos",
    json={"userId": 1, "title": "Complete Module 4", "completed": False},
)
todo = response.json()
todo_id = todo["id"]
print("POST /todos")
print("Status:", response.status_code)
print("Result: Created todo with id", todo_id)
print()

# 2. READ
response = requests.get("https://jsonplaceholder.typicode.com/todos/" + str(todo_id))
print("GET /todos/" + str(todo_id))
print("Status:", response.status_code)
if response.status_code == 200:
    print("Result: Found the todo")
else:
    print("Result: Not found (JSONPlaceholder does not save POSTed data)")
print()

# 3. UPDATE
response = requests.patch(
    "https://jsonplaceholder.typicode.com/todos/" + str(todo_id),
    json={"completed": True},
)
print("PATCH /todos/" + str(todo_id))
print("Status:", response.status_code)
if response.status_code == 200:
    print("Result: Marked the todo as completed")
else:
    print("Result: Update failed")
print()

# 4. READ AGAIN
response = requests.get("https://jsonplaceholder.typicode.com/todos/" + str(todo_id))
print("GET /todos/" + str(todo_id))
print("Status:", response.status_code)
if response.status_code == 200:
    print("Result: Found the todo, completed =", response.json()["completed"])
else:
    print("Result: Not found, so the update cannot be verified")
print()

# 5. DELETE
response = requests.delete("https://jsonplaceholder.typicode.com/todos/" + str(todo_id))
print("DELETE /todos/" + str(todo_id))
print("Status:", response.status_code)
if response.status_code == 200:
    print("Result: Deleted the todo")
else:
    print("Result: Delete failed")
print()

# 6. VERIFY
response = requests.get("https://jsonplaceholder.typicode.com/todos/" + str(todo_id))
print("GET /todos/" + str(todo_id))
print("Status:", response.status_code)
if response.status_code == 404:
    print("Result: Todo not found, as expected after deletion")
else:
    print("Result: Todo still exists")