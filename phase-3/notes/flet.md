# Flet

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes (Units 3 and 4)

---

## What Flet is

**Flet** is a Python framework for building cross-platform apps. It wraps Google's **Flutter**, so you get Flutter's UI while writing only Python: no HTML, CSS or React.

One codebase can run as a desktop (Windows, macOS, Linux), web, Android or iOS app.

Docs, tutorials and a control gallery: [flet.dev](https://flet.dev).

---

## Setup

Needs **Python 3.10 or newer** (`python --version`). Always work inside a virtual environment, or you will hit "command not recognised" problems.

```bash
python -m venv venv
venv\Scripts\activate          # Windows PowerShell
source venv/bin/activate       # macOS / Linux
pip install flet

flet create my_app             # scaffold a project
flet run my_app                # run it, with hot reload
```

Helpful VS Code extensions: **Python** (Microsoft) and **Flet**. Not required, but they give autocomplete and hover docs.

### Project structure from `flet create`

| Path | Purpose |
|---|---|
| `src/main.py` | Entry point. `main(page)` builds the first screen. |
| `src/assets/` | Icons, splash screen, images. Keep it light or the app gets heavy. |
| `pyproject.toml` | Name, company, dependencies. |
| `README.md`, `tests/` | Come with the template. |

---

## Layout controls

| Control | Arranges children |
|---|---|
| `ft.Column` | Vertically, one below another |
| `ft.Row` | Horizontally, side by side |
| `ft.Stack` | On top of each other, last added on top (like a pile of books) |
| `ft.Container` | Holds **one** child and styles it: background colour, padding, border radius, size, alignment |

A Container's single child can be a Row or Column holding many controls, so they nest freely.

### Alignment

- `alignment` on a Column or Row positions children along the **main axis** (vertical for a Column, horizontal for a Row).
- `horizontal_alignment` / cross-axis alignment positions them across it.
- `ft.MainAxisAlignment.SPACE_BETWEEN` pushes children to opposite ends (e.g. "Remember me" left, "Forgot password" right).

### Padding vs margin

**Padding** is space *inside* a container, between its edge and its content. **Margin** is space *outside* it.

### Colours

Two ways shown: a hex string such as `"#0084A8"`, or a named constant such as `ft.Colors.RED` / `ft.Colors.WHITE`.

### Sizing relative to the page

```python
ft.Container(height=page.height * 0.7, width=page.width * 0.5)
```

---

## Login page (Flet video 2)

Structure: blue full-page Container -> white Container with rounded corners -> Column of controls:

- "Login" title (`ft.Text`, size 40, bold)
- Row of icon (`ft.Icons.PERSON`) + "Username" label, then a `ft.TextField` with hint text
- Password field with `password=True` and `can_reveal_password=True` (the eye icon)
- Row: Checkbox "Remember me" and "Forgot password" text, spaced apart
- Hidden error text (`visible=False`)
- Login button in a Container with padding

This video was layout only. Nothing was wired to logic yet.

---

## Making it interactive (Flet video 3)

- Move any control you need to read or change into a **variable** outside the layout, so event handlers can reach it.
- Read input with `username.value`.
- After changing a control's properties, call **`page.update()`** or the change will not show.
- Handlers receive an event: `def login_click(e): ...`, attached with `on_click=login_click`.
- Show the error with `error_message.visible = True`, and hide it again after a correct login.
- **Security:** always say "invalid username or password", never which one was wrong. Revealing that a username exists helps attackers.
- To make plain text clickable, wrap it in `ft.GestureDetector(content=..., on_tap=handler)`. It also supports long press, double tap and more.


---

## Unit 4: Structuring larger apps (Flet video 4)

### Project structure

Don't keep everything in `main.py`. A 5,000-line main file is unmanageable and nobody else can work on it with you. `main.py` only wires things together.

| Folder | Holds |
|---|---|
| `pages/` | Full screens, e.g. `pages/login.py`, `pages/register.py`, `pages/home.py` |
| `components/` | Reusable building blocks that aren't a full page, e.g. `components/reset_password.py` |
| `assets/data/` | Data files, e.g. `users.json` |

A **component** is like a template: an online shop's product card (image, label, price, add-to-cart button) is one component repeated for every product. Rule of thumb: if it's not a full page, it's probably a component.

```python
# pages/login.py
def login_page(page: ft.Page):
    ...
    return body              # return the layout instead of page.add() inside main

# main.py
from pages.login import login_page

def main(page: ft.Page):
    page.add(login_page(page))
```

When you write your own page functions, you must pass `page` in yourself. `ft.app(target=main)` only does that for `main`.

Test after every significant change, so when something breaks you know which change did it.

### AlertDialog (modal)

Two kinds of dialog: ones that just show information, and ones the user interacts with. Flet's gallery at flet.dev has ready-made ones (AlertDialog, date picker, SnackBar...).

```python
dialog = ft.AlertDialog(
    modal=True,                                  # user must use a button to close it
    title=ft.Text("Confirm username"),
    content=ft.Column([username, error_message], tight=True),
    actions=[
        ft.TextButton("Cancel", on_click=on_cancel),
        ft.TextButton("Next", on_click=on_next),
    ],
)

def show_forgot(e):
    page.show_dialog(dialog)                     # open it

def on_cancel(e):
    page.pop_dialog()                            # close it
```

- `actions` are the buttons along the bottom (Yes / No, Cancel / Next).
- `tight=True` on the content Column removes the extra white space that makes the dialog too tall.
- A dialog can change itself in place: after the username is found, swap `dialog.title`, `dialog.content` (password + confirm password) and `dialog.actions` (Cancel + Save), then `page.update()`. Update the **page**, because the dialog belongs to the page.
- "Forgot password" is plain text, so wrap it in `ft.GestureDetector(on_tap=show_forgot)`.

### Reading and writing a JSON file

```python
import json, os

def load_users():
    path = os.path.join(base_dir, "data", "users.json")   # base_dir: the app's data/assets folder
    with open(path, "r") as f:
        return json.load(f)                      # file -> list of dicts

def save_users(users):
    with open(path, "w") as f:
        json.dump(users, f, indent=2)            # indent just makes it readable
```

- `json` converts between the file and Python objects; `os` / the path helpers find the right folder, because Android, iOS, Windows and the browser each store app data differently. In development it falls back to your local folder.
- `"r"` reads, `"w"` writes (overwrites).
- To update one user: loop over the list, find the matching username, replace that entry, `break` (no need to check the rest), then write the whole list back.
- Compare usernames with `.lower()` on both sides so "Megan" and "megan" match.
- Before looking anything up, check the field isn't empty.

### Session storage

A variable inside a function is only visible inside that function. To use the found user later (in the Save handler), store it for the session:

```python
page.session.store.set("user", user)   # only set it once you know it isn't None
user = page.session.store.get("user")
page.session.store.remove("user")      # e.g. on log out
```

Session storage lives as long as the app is running. (Cookie storage is similar but with different rules for how long it lives.)

Reset password flow: confirm username -> if not found, show "Username not found" -> if found, store user in session and switch dialog to new password + confirm -> on Save, check they match ("Passwords don't match" otherwise) -> update the user's password, save the JSON, close the dialog.

---

## Unit 4: Navigating between screens (Flet video 5)

### Pages return a View with a route

```python
def login_page(page):
    ...
    return ft.View(route="/login", controls=[body])
```

A **route** is the page's address, like `/home` or `/register` in a website URL.

### main.py is the register of routes

Like a school register: when someone asks for a page, `main` knows where to send them.

```python
def main(page: ft.Page):

    def route_change(e=None):
        page.views.clear()                       # start from a clean sheet
        if page.route in ("/", "/login"):        # "/" is the root route
            page.views.append(login_page(page))
        elif page.route == "/home":
            page.views.append(home_page(page))
        elif page.route == "/register":
            page.views.append(register_page(page))
        else:                                    # unknown route -> landing page
            page.views.append(login_page(page))
        page.update()

    async def view_pop(e):
        page.views.pop()                         # remove the current screen
        top_view = page.views[-1]                # [-1] = last item = page underneath
        await page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()                               # call once to show the first page
```

- Views are a **stack**: `/home` -> `/products` -> `/products/7` -> `/products/7/edit`. Back pops one off at a time until you're where you started.
- Changing route is **asynchronous** (a coroutine), so the function is `async` and uses `await`. You'll see the same pattern with APIs.
- The `view_pop` function looks the same in almost every app.

### Navigating

```python
import asyncio

asyncio.create_task(page.push_route("/home"))    # e.g. after a successful login
```

Every route you navigate to must also be handled in `route_change`, or the user lands back on login.

### Other bits from the demo

- **Register page**: username, name, password, confirm password, a terms and conditions checkbox. Before saving: fields not empty, passwords match, terms accepted. New user is appended to the list, then the file is rewritten.
- Terms and conditions are just another AlertDialog; Accept ticks the checkbox, Decline unticks it.
- `os.makedirs(folder, exist_ok=True)` creates the data folder if it doesn't exist yet, so there's something to write to.
- `scroll=ft.ScrollMode.AUTO` on a Column makes it scroll once its content is taller than the screen.
- **SnackBar**: the small message at the bottom ("Account registered successfully"). Shown like a dialog: `page.show_dialog(ft.SnackBar(ft.Text("...")))`.
- Run as a **web app** instead of desktop: `flet run --web` (the routes then appear in the browser's address bar).

### Also tested in the Unit 4 summative

- `page.go("/home")` changes `page.route`, which fires `on_route_change` automatically.
- `page.views` is a list of Views; the last one is the screen on top.
- Forgetting `page.update()` after appending a View means the screen doesn't change.
- Older Flet versions show a dialog with `page.open(dialog)` (+ `page.update()`); newer ones use `page.show_dialog()` / `page.pop_dialog()`.
- **`page.client_storage.set("key", value)`** persists small values after the app is closed and reopened (unlike session storage or plain variables). E.g. save the last route on exit and restore it on start.
- **`page.theme`** sets colours (and other styling) once for the whole app instead of on every button. Shared constants do the same for padding and spacing.
- Change a button's look after a click by updating its `bgcolor` in `on_click`, then `update()`.
- Ask for confirmation in an AlertDialog before destructive actions like restarting a quiz.
