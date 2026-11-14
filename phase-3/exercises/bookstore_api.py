import requests

# Copy this from the books resource page on mockapi.io
API_URL = "https://6ae07ddebe3bc8fead9757f3.mockapi.io/api/books"


def get_books():
    """GET every book and print the list with the status code."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        print("Books:", response.json())
        print("Status:", response.status_code)  # 200
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error:", err)


def get_book(book_id):
    """GET a single book by id."""
    try:
        response = requests.get(API_URL + "/" + book_id)
        response.raise_for_status()
        print("Book:", response.json())
        print("Status:", response.status_code)  # 200
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error:", err)  # 404 once the book is deleted


def add_book(book):
    """POST a new book."""
    try:
        response = requests.post(API_URL, json=book)
        response.raise_for_status()
        print("Added:", response.json())
        print("Status:", response.status_code)  # 201
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error:", err)


def update_book(book_id, book):
    """PUT a replacement for an existing book."""
    try:
        response = requests.put(API_URL + "/" + book_id, json=book)
        response.raise_for_status()
        print("Updated:", response.json())
        print("Status:", response.status_code)  # 200
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error:", err)


def delete_book(book_id):
    """DELETE a book by id."""
    try:
        response = requests.delete(API_URL + "/" + book_id)
        response.raise_for_status()
        print("Deleted:", response.json())
        print("Status:", response.status_code)  # 200
        return response.json()
    except requests.exceptions.HTTPError as err:
        print("HTTP error:", err)


# a. GET all books
get_books()

# b. POST a 6th book
add_book({"id": "6", "title": "Born a Crime", "author": "Trevor Noah", "rating": "9"})

# c. PUT: replace book 1
update_book("1", {"id": "1", "title": "Sapiens", "author": "Yuval Noah Harari", "rating": "8"})

# d. DELETE book 2, then GET it again to confirm it's gone (404)
delete_book("2")
get_book("2")

# Final list after all four operations
get_books()
