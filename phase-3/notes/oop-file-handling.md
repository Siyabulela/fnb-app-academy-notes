# Object-Oriented Programming, File Handling and Errors

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes (Unit 2)

---

## What OOP is

**Object-oriented programming (OOP):** a programming style that groups related **data** (attributes) and **functionality** (methods) into one self-contained unit called an **object**.

Real-world picture: a phone. Battery level, volume and brightness are its data. Pressing the volume button is an action. Both live inside the phone, not somewhere separate.

| Term | Meaning |
|---|---|
| **Class** | The blueprint. Describes what an object stores and can do. Does nothing on its own. |
| **Object** | A specific instance built from a class. This is what you actually use. |
| **Instantiation** | Creating an object from a class: `c = Cat("Suzy")` |

### Why use OOP

1. **Reusability:** build the box once, use it everywhere.
2. **Maintainability:** one place to fix a bug (a wrong `/` instead of `*` gets fixed once).
3. **Organisation:** related things live together.
4. **Abstraction:** use something complex without knowing how it works inside, like flicking a light switch.

---

## Classes in Python

```python
class Cat:
    def __init__(self, name):      # constructor, runs automatically on creation
        self.name = name           # instance attribute

    def meow(self):                # method: every method takes self first
        print(f"Meow, my name is {self.name}")

c = Cat("Suzy")
bob = Cat("Bob")
c.meow()            # Meow, my name is Suzy
c.name = "Tiffany"  # change one object's attribute
bob.meow()          # Bob is unaffected
```

- `__init__` is the **constructor**. If it takes a parameter, you must pass it when creating the object, or you get a "missing argument" error.
- `self` means **this particular object**. Each object has its own copy of its attributes.
- Access attributes and methods with the dot: `c.name`, `c.meow()`.
- Methods can take extra parameters after `self`.
- Common bug: `title = title` inside `__init__` only sets a local variable. It must be `self.title = title`.

---

## Composition vs inheritance

| | Composition | Inheritance |
|---|---|---|
| Relationship | **has-a** (a zoo *has* animals) | **is-a** (a snake *is an* animal) |
| How | One class holds instances of another | A child class takes on a parent's attributes and methods |
| Benefit | Add new animal types without changing the Zoo class | Reuse shared code, no duplication |

### Composition

```python
class Zoo:
    def __init__(self, name, animals):
        self.name = name
        self.animals = animals      # a list of Animal objects

for a in zoo.animals:
    a.make_sound()                  # use each object's own method
```

A "manager" class (Zoo, Notebook) owns a collection of objects and handles loading, saving, adding and deleting them. `self.notes.append(new_note)` adds to *this* notebook's list.

### Inheritance

```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"My name is {self.name}")

class Snake(Animal):                       # Snake inherits from Animal
    def __init__(self, name, age, length):
        super().__init__(name, age)        # call the parent constructor
        self.length = length               # attribute only snakes have

    def make_sound(self):                  # override
        print("Hiss")
```

- Parent = **superclass / base class**. Child = **subclass**.
- A parent can have **many** children.
- `super()` calls the parent class directly above.
- If a child defines no `__init__`, Python uses the parent's.
- A method defined only in one child (e.g. `Lion.run()`) is **not** available to its siblings. `snake.run()` crashes with an AttributeError.

### Polymorphism (method overriding)

Different classes in an inheritance family use the **same method name** but each does its own thing. Dog and Duck both have `make_sound()`; one says woof, the other quack.

---

## Long-term storage

Variables only exist while the program runs. When it ends, the data is gone. Files keep it.

### Text files

```python
f = open("test.txt", "r")   # open(path, mode)
print(f.read())
```

| Mode | Effect |
|---|---|
| `"r"` | Read |
| `"w"` | Write, **overwrites** the file (creates it if missing) |
| `"a"` | Append to the end |
| `"x"` | Create, fails if the file exists |

### JSON files

JSON maps cleanly onto Python lists and dictionaries. Use the built-in `json` module.

```python
import json

with open("zoo_animals.json", "r") as f:
    animals = json.load(f)          # file -> list/dict

with open("new_animals.json", "w") as f:
    json.dump(animals, f)           # list/dict -> file
```

| Function | Works with |
|---|---|
| `json.load(f)` / `json.dump(data, f)` | **File** objects |
| `json.loads(s)` / `json.dumps(data)` | **Strings** |

Load a list of dictionaries, then loop over it to instantiate objects. Save immediately after every change so nothing is lost if the app closes.

---

## Error handling

```python
try:
    f = open("notes.json", "r")
    notes = json.load(f)
except FileNotFoundError as fnf:
    print(f"Could not find {fnf.filename}, starting fresh")
    notes = []
finally:
    print("Always runs")
```

- **try:** code that might fail.
- **except:** catches a specific error. Every `try` needs at least one; you can have several.
- **finally:** runs no matter what.
- Name the exception you expect (`FileNotFoundError`, `ZeroDivisionError`, `TypeError`). It makes the failure case clear and lets you reason about the program's state at that point.
- `"age: " + 25` raises a **TypeError**.
- Wrap file operations in try/except: a missing or corrupted file should not crash the app.

---

## Putting it together (OOP video 5)

The final video builds a **zoo visitor tracker**: a menu loop (visit an animal, add an animal, view stats, quit), Animal subclasses with their own extra attributes (an elephant's trunk length, a snake's venom potency, a lion's claws), a Zoo class that manages them, and JSON storage so visit counts survive restarting the program.
