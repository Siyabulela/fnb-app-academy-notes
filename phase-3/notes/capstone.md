# Capstone app: build, test and refine

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes (Unit 6)

The first Unit 6 video (the back end) is unavailable on YouTube. These notes cover the Unit 6 study notes and the second video: building the Flet front end for a **Local Events** app that talks to a back end running on `localhost:8000`.

---

## Study notes (Unit 6 book)

### The software development process

**Plan -> design -> build -> test -> iterate**, then loop build-test-iterate again and again until the deadline.

- Plan: confirm your design brief. Design: finalise the data model and screens.
- Treat it as a **loop**, not one long build followed by a rushed test at the end.

### Integrate everything

The capstone should combine earlier units naturally, not use every technique for its own sake:

- at least one **class** modelling a real thing (e.g. an `Expense`),
- data that **persists** (JSON file or a live API),
- a **multi-view** Flet interface with **consistent theming** (e.g. Home view + History view).

### Debugging

- Don't guess randomly.
- Read the **traceback from the bottom up**: the last line is the exception type and message; the lines above show the chain of calls that led there.
- **Print debugging**: temporary `print()` calls to see a variable's real value at a point, versus what you assumed.
- **Isolate** the bug: reproduce it with the smallest possible piece of code instead of debugging the whole app.

### Peer testing

- A peer who's never seen the app finds what you can't: confusing labels, a button that doesn't do what its text says, a flow that's only obvious to you.
- How to run it: tell them **only the app's purpose**, ask them to complete the main task, then **watch silently** and note where they hesitate or get stuck. Don't give step-by-step instructions or do it for them.
- Feed what you saw into the next iteration.

### UI polish (do it last)

- Consistent spacing and padding on every screen.
- One accent colour applied everywhere via **`page.theme`**, not per control.
- Readable font sizes; icons that **support** text labels rather than replace them.
- Polish only after the core works. Polishing a broken feature wastes time you should spend fixing it.

### Packaging and documentation

- Clear folder structure: `main.py`, supporting modules, a data or assets folder.
- A short **README**: what the app does and how to run it.
- It lets an assessor (or future employer) run your work without having to ask you.

---

## Build order used in the demo

1. **Page setup first**: easy code that gives you momentum.
2. Login screen, then sign-up screen.
3. Navigation between them.
4. Connect to the back end (API helper functions).
5. Events list, event detail, saved events.
6. Run it, fix errors, run again.

```python
import flet as ft

def configure_page(page: ft.Page) -> None:
    page.title = "Local Events"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 450
    page.window.height = 700
```

---

## Login and sign-up screens

Each screen is a `build_..._view(page, state)` function. `state` is a dict holding who is logged in, e.g. `state["user_email"]`. (Like logging into Facebook on someone else's phone: the app shows *your* stuff because of the state.)

Give users the cues they're used to: label, hint text, prefix icon, rounded border, the right keyboard.

```python
email_input = ft.TextField(
    label="Email address",
    hint_text="example@gmail.com",
    prefix_icon=ft.Icons.EMAIL_OUTLINED,
    border_radius=10,
    keyboard_type=ft.KeyboardType.EMAIL,
)
password_input = ft.TextField(label="Password", password=True, can_reveal_password=True,
                              prefix_icon=ft.Icons.LOCK_OUTLINE, border_radius=10)
error_text = ft.Text("", color=ft.Colors.RED_ACCENT_400, size=12, visible=False)

def show_error(message):          # one function instead of repeating error code everywhere
    error_text.value = message
    error_text.visible = True
    page.update()
```

Button that calls an async handler:

```python
login_button = ft.ElevatedButton(
    "Login", width=300, height=50,
    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10),
                         color=ft.Colors.WHITE, bgcolor=ft.Colors.BLUE_900),
    on_click=lambda e: page.run_task(handle_login_click, e),
)
```

A **lambda** is a small one-off function, handy when you only need it in one place.

### Validation in the handler

```python
async def handle_login_click(e: ft.ControlEvent) -> None:
    email = (email_input.value or "").strip()       # strip() removes spaces at the start and end
    password = password_input.value or ""
    if not email or not password:
        show_error("Please fill in all the fields"); return
    if "@" not in email or "." not in email.split("@")[-1]:
        show_error("Enter a valid email"); return
    login_button.disabled = True                     # stop double clicks while waiting
    page.update()
    try:
        confirmed_email = await api_login(email, password)
    except Exception as ex:
        show_error(str(ex))
        login_button.disabled = False
        page.update()
        return
    login_button.disabled = False
    state["user_email"] = confirmed_email
    await show_events(page, state)
```

Sign-up adds: confirm password, **at least 6 characters**, and "Passwords do not match". The "Already have an account? Log in" link is a transparent button that calls `show_login`.

---

## Swapping screens on one page

Think of the page as a theatre **stage**: one stage, different scenes.

```python
def set_content(page, control):
    page.controls.clear()
    page.add(control)
    page.update()

def show_login(page, state):
    state["user_email"] = None                       # logging out = clear the state
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    set_content(page, build_login_view(page, state))
```

---

## Talking to the back end with httpx

```python
import httpx

API_BASE_URL = "http://localhost:8000"     # could come from a .env file

async def api_request(method: str, path: str, **kwargs):
    url = f"{API_BASE_URL}{path}"
    try:
        async with httpx.AsyncClient(timeout=8.0) as client:
            response = await client.request(method, url, **kwargs)
    except httpx.ConnectError:
        raise Exception("Could not connect to the backend")
    except httpx.TimeoutException:
        raise Exception("The backend took too long to respond")
    except httpx.RequestError as ex:
        raise Exception(f"Network error: {ex}")

    if response.status_code >= 400:
        try:
            detail = response.json().get("detail", response.text)
        except ValueError:
            detail = response.text
        if isinstance(detail, list):                 # validation errors come as a list
            detail = "; ".join(item.get("msg", str(item)) for item in detail)
        raise Exception(str(detail))
    return response.json()

async def api_login(email: str, password: str) -> str:
    data = await api_request("POST", "/login", json={"email": email, "password": password})
    return data["email"]
```

- `async` / `await` so the app doesn't freeze while waiting for the server.
- **localhost** = your own machine; **8000** = the port the back end listens on.
- Turn every failure (can't connect, timeout, 4xx/5xx) into a readable message for `show_error`.
- `isinstance(x, SomeClass)` checks whether `x` is that type.
- `api_register` is the same shape, posting to `/register`.

---

## Events screens

- Categories: **All, Music, Markets, Sports, Community, Saved**.
- A dict maps each category to an icon and colour, with a default for anything unknown:

```python
CATEGORY_STYLES = {
    "Music": (ft.Icons.MUSIC_NOTE_ROUNDED, ft.Colors.PURPLE_400),
    "Markets": (ft.Icons.STOREFRONT_ROUNDED, ft.Colors.ORANGE_700),
    "Sports": (ft.Icons.SPORTS_SOCCER_ROUNDED, ft.Colors.GREEN_600),
    "Community": (ft.Icons.PEOPLE_ROUNDED, ft.Colors.BLUE_700),
}
DEFAULT_STYLE = (ft.Icons.EVENT, ft.Colors.GREY_600)

def style_for(category):
    return CATEGORY_STYLES.get(category, DEFAULT_STYLE)
```

- Category filter = a `Row(wrap=True)` of `ft.Chip`s; the active one is `selected`, "Saved" gets a bookmark icon, `on_select` reloads the list for that category.
- Each event is a card; tapping it opens an **event detail** view with an "About event" section and a back button.
- A **save / bookmark** toggle (async handler) adds or removes the event from Saved.

## Running it

1. Start the back end first (the server, uvicorn, on port 8000).
2. Then the front end: `cd frontend/src` and `python main.py`.
3. Expect errors on the first run ("Something went wrong on the server"); fix and rerun.

Advice from the end of the video: consistency and determination; the code won't work first time most of the time.
