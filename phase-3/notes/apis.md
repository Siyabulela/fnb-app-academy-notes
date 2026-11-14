# APIs and live data

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes (Unit 5)

---

## What an API is (API video 1)

**API** = Application Programming Interface: a set of defined rules that lets two or more software applications talk to each other.

Why APIs matter:

1. **System integration**: separate apps work together.
2. **Hide complexity**: you use a service without seeing the code behind it.
3. **Task automation**: background jobs run without someone doing them by hand.

### JSON

Data travels as **JSON**: key-value pairs, like a dictionary where the key is the word you look up and the value is its meaning.

```json
{"name": "Bob"}
```

A list of objects is a JSON **array**: `[{...}, {...}]`. String values must be in double quotes.

### REST

**REST** (Representational State Transfer) sends requests from the client to a web server over **HTTP**. Four methods map onto create / read / update / delete:

| Method | Does | Example |
|---|---|---|
| `POST` | **Create** a new resource | add a new song |
| `GET` | **Read** a resource | fetch all songs, or song 3 |
| `PUT` | **Replace** an existing resource | swap the car record for a bus |
| `DELETE` | **Remove** a resource | delete song 2 |

### Status codes

| Range | Meaning |
|---|---|
| **2xx** | Success. `200` OK, `201` Created (what a POST returns) |
| **4xx** | The **client's** request was wrong. `404` Not Found = bad URL or the resource doesn't exist |
| **5xx** | The **server** has a problem, e.g. it's down |

Client/server flow: browser (client) -> API -> web server queries its database -> results back through the API -> browser shows them.

---

## A practice API with mockapi.io (API video 2)

[mockapi.io](https://mockapi.io) lets you create a dummy live REST API to practise against.

1. Sign up / sign in, click **+** to create a project (e.g. an album).
2. Add a **resource** (e.g. `songs`). The resource name becomes the path: `https://<id>.mockapi.io/<prefix>/songs`.
3. Set the fields' types (keep them consistent: the demo makes everything `string`).
4. Under **Data**, paste a JSON array of objects, e.g. `{"id": "1", "name": "...", "rate": "10"}`.
5. Click the resource name to open its JSON in the browser, and copy **that** address-bar URL as your `API_URL`.

mockapi says "invalid JSON" but not where. Usual culprit: a string value missing its double quotes.

Install the library: `pip install requests`.

---

## Calling it from Python (API videos 3 and 4)

```python
import requests

API_URL = "https://<id>.mockapi.io/api/songs"

# GET: read all songs
try:
    response = requests.get(API_URL)
    response.raise_for_status()              # turns a 4xx/5xx into an exception
    print("Songs received:", response.json())
    print("Status:", response.status_code)   # 200
except requests.exceptions.HTTPError as err:
    print("HTTP error:", err)

# POST: create
new_song = {"id": "6", "name": "Slow Jam", "rate": "10"}
response = requests.post(API_URL, json=new_song)   # status 201 Created

# PUT: replace song 1
updated = {"id": "1", "name": "Spaceship", "rate": "7"}
response = requests.put(API_URL + "/1", json=updated)   # 200

# DELETE: remove song 2
response = requests.delete(API_URL + "/2")
print("Deleted:", response.json())
```

- `response.json()` turns the reply into Python lists / dicts.
- `raise_for_status()` + `try` / `except requests.exceptions.HTTPError` means a bad request prints an error instead of crashing the program.
- A single resource is `API_URL + "/<id>"`. The id must be a **string** to join it with `+`, otherwise you get "unsupported operand types".
- After a DELETE, a GET for that id returns **404 Not Found**.
- Keep field names and types consistent between your code and the API (`rate` vs `rating`, string vs number) or updates misbehave.
- mockapi adds its own `createdAt` and `avatar` fields; ignore them.
- Triple quotes `""" ... """` around a block comment it out so it won't run.
