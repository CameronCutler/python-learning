# API Documentation

## JSONPlaceholder

- **Base URL:** `https://jsonplaceholder.typicode.com`
- **Authentication:** None

### Endpoints Tested

| Method   | Path              | Description                                                 | Example response shape                                                                     |
| -------- | ----------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `GET`    | `/users`          | Returns a collection of users.                              | `[{"id": 1, "name": "Leanne Graham", "email": "...", "company": {...}, "address": {...}}]` |
| `GET`    | `/users/1`        | Returns the specific user with ID 1.                        | `{"id": 1, "name": "Leanne Graham", "email": "...", "company": {...}, "address": {...}}`   |
| `GET`    | `/posts?userId=3` | Returns posts matching a query parameter for user 3.        | `[{"id": 21, "title": "...", "body": "...", "userId": 3}]`                                 |
| `GET`    | `/users/1/posts`  | Returns the nested collection of posts belonging to user 1. | `[{"id": 1, "title": "...", "body": "...", "userId": 1}]`                                  |
| `POST`   | `/posts`          | Sends a JSON body to create a post.                         | `{"title": "Hello", "body": "API explorer test", "userId": 1, "id": 101}`                  |
| `DELETE` | `/posts/1`        | Requests deletion of the post with ID 1.                    | `{}`                                                                                       |
| `GET`    | `/users/9999`     | Tests a missing specific resource.                          | An empty response body with HTTP status `404`                                              |

### Rate Limits Observed

No rate limit was hit during testing, and no request limit was shown in the explored response headers. JSONPlaceholder is a testing API, so it does not appear to enforce a user-visible rate limit in this exercise.

### One Surprise or Unexpected Result

`POST /posts` returned status `201 Created` with a generated ID of `101`, and `DELETE /posts/1` returned a successful response, but JSONPlaceholder is a simulated API. It does not permanently store the new post or delete the real sample post. This means API calls return realistic responses for testing without changing the server's underlying sample data.

## PokeAPI

- **Base URL:** `https://pokeapi.co/api/v2`
- **Authentication:** None

### Endpoints Tested

| Method | Path                     | Description                                                                 | Example response shape                                                                                                                            |
| ------ | ------------------------ | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `GET`  | `/pokemon?limit=5`       | Returns a collection of the first five Pokemon plus pagination information. | `{"count": 1302, "next": "...", "previous": null, "results": [{"name": "bulbasaur", "url": "..."}]}`                                              |
| `GET`  | `/pokemon/charizard`     | Returns detailed information for a specific Pokemon.                        | `{"id": 6, "name": "charizard", "height": 17, "weight": 905, "types": [{"type": {"name": "fire"}}], "abilities": [{"ability": {"name": "..."}}]}` |
| `GET`  | `/type/fire`             | Returns the type resource and the Pokemon associated with the fire type.  | `{"id": 10, "name": "fire", "pokemon": [{"pokemon": {"name": "charmander", "url": "..."}}]}`                                           |
| `GET`  | `/ability/blaze`         | Returns details for the blaze ability, including translated names and Pokemon that have it. | `{"id": 66, "name": "blaze", "names": [{"name": "...", "language": {"name": "en"}}], "pokemon": [{"pokemon": {"name": "charmander", "url": "..."}}]}` |
| `GET`  | `/pokemon/not-a-pokemon` | Tests an invalid Pokemon name.                                              | PokeAPI's JSON `404` error response                                                                                                               |

### Rate Limits Observed

No rate-limit headers or HTTP `429 Too Many Requests` response were observed during testing. The API is free and no authentication was needed, but production use should still follow PokeAPI's published usage guidance.

### One Surprise or Unexpected Result

The request for `not-a-pokemon` did not crash the script. PokeAPI returned an HTTP `404`, and the `APIClient.request()` method detected `response.ok == False`, printed the failure, and stopped before attempting to summarize the JSON as Pokemon data.
