# Flet

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes (Unit 3)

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

Next up in the course: navigating between pages (sign up, forgot password, home).
