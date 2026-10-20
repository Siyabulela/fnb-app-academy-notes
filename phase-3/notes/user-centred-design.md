# User-Centred Design

FNB App Academy: Future-Ready Digital Entrepreneurial Skills (UJ), Phase 3 study notes

---

## What user-centred design is

**User-centred design (UCD):** every decision about an app (features, layout, wording) starts from the needs of the person using it, not from what is easiest to build.

Before any code, ask three questions:
1. **Who** is this for?
2. **What problem** are they trying to solve?
3. What does **success** look like from *their* point of view?

Skipping this is the most common reason apps get built that nobody wants to use.

---

## The five stages of design thinking

| Stage | What you do |
|---|---|
| **Empathise** | Research the target user's real needs and frustrations |
| **Define** | Turn the research into a clear problem statement |
| **Ideate** | Brainstorm as many solutions as possible, no judging yet |
| **Prototype** | Build a cheap, low-effort version of the best idea: a sketch, not working code |
| **Test** | Show it to real users and use their feedback to improve it |

The stages are **not strictly linear**. Testing often sends you back to an earlier stage.

---

## Writing a problem statement

One clear sentence covering **who** has the problem, **what** the problem is, and **why** it matters.

> Small township spaza shop owners struggle to track daily stock levels, resulting in lost sales from items running out unnoticed.

Rules:
- Name a **specific user** and a **specific pain point**.
- **Never mention a solution or technology.** "Spaza owners need a stock app" is a *solution* statement. It shuts out better ideas before they are explored.

---

## Personas and target users

**Persona:** a short, semi-fictional profile of a real segment of your users, covering:
- goals
- context
- tech comfort level
- constraints (limited data, an older Android phone, low English literacy)

Personas stop a team designing for an imagined "everyone". Check every feature against: **would this actually help our persona?**

---

## User flows and wireframes

| | User flow | Wireframe |
|---|---|---|
| **Shows** | The sequence of screens and taps to finish a task, from opening the app to reaching the goal | The layout of **one** screen: where the title, buttons and inputs sit |
| **Format** | Diagram or numbered list | Boxes and labels, no colour or styling |

Wireframes are **deliberately rough** (pencil and paper, basic shapes) so you can test the structure of an idea cheaply, before spending time on code or visual design.

---

## Accessible vs inclusive design

**Accessible design:** the app stays usable for people with visual, hearing, motor or cognitive differences.
- enough colour contrast for low vision
- text alternatives for icons
- tap targets big enough for limited fine motor control

**Inclusive design** goes further and plans for real-world constraints:
- small screens
- expensive mobile data
- older, low-memory devices
- low digital literacy
- multiple home languages

Design for these **from the start**, not as patches later. The app then works for far more of the intended audience.

---

## Scoping with MoSCoW

There are always more possible features than time to build them.

| Category | Meaning |
|---|---|
| **Must-have** | The app is broken or pointless without it |
| **Should-have** | Important, but the app still works at launch without it |
| **Could-have** | A nice extra if time allows |
| **Won't-have** | Explicitly out of scope for this version |

Scoping the capstone around a **realistic Must-have list**, not a wish list, is the single biggest predictor of finishing a working project on time.

---

## Linking business value to features

Phase 2 concepts carry into Phase 3:
- **Value proposition:** the specific benefit the product delivers.
- **Target market:** who specifically would pay for or use it.

Every core feature should trace back to one of these. A feature that supports neither goes to **Could-have or Won't-have**, however fun it would be to build.

---

## Worked example: a community events app (Design Thinking video 2)

The whole process applied to one idea: an events finder for young people in South African townships.

| Stage | Applied to the example |
|---|---|
| **Empathise** | Users are 16 to 25, living in a township. They hear about sports days, career workshops and music nights through WhatsApp groups and word of mouth, so they often find out too late. They have a smartphone but little data. Persona: 19, lives in Soweto, wants to find local events without burning data. |
| **Define** | *Young people in South African townships miss out on local events because there is no simple, data-light way to discover what is happening near them.* It names the user and the problem, nothing else. |
| **Ideate** | List without judging: events sorted by date, a map view, category filters, reminders, a data-light text-only mode. |
| **Evaluate** | For each idea ask: can I build it with my skills and time? Does it solve the problem? Does it work on limited data? The date-sorted text list passes all three, so it becomes the core. |
| **Prototype** | Three hand-drawn screens: **Home** (event titles + category filters), **Event details** (address, time, organiser, description), **About** (what the app is for). |

Reminders were dropped from the prototype: useful, but the phone's own alarm already covers it, so it is a nice-to-have, not a need.

Link back to Phase 2: target market is township youth, value proposition is **data-light community event discovery**. Design thinking and entrepreneurship are one process, not two.

---

## Wireframes in practice (Design Thinking video 3)

A **wireframe** is a simple, low-detail visual plan of a screen: what goes where, and what happens when you tap something. Boxes, labels and arrows are enough. Colours, fonts and images are optional extras.

- Usually made by UI/UX designers and handed to programmers to build.
- **Low fidelity:** paper, Balsamiq. **Higher fidelity:** Figma (real buttons, colour, shapes). Also Canva, MockFlow, Miro.
- Any tool is allowed. Paper is fastest; Figma gives a better feel for the finished app.

---

## Inclusive design: the four principles

In South Africa inclusive design is essential, not optional: many languages and cultures, different abilities, and connections from 2G to 5G.

| Principle | What it means |
|---|---|
| **Contrast** | Text must stand out from its background. Never very light grey text on white. |
| **Font size** | People's eyesight differs. Body text should not go below about **14 pt**. If users squint, they don't come back. |
| **Plain language** | Short, familiar words, especially on buttons: **Search** not "Initiate Query Submission", **Next**, **Back**. |
| **Data efficiency** | Every image and video costs the user data. Keep heavy media off screens people can't avoid. Most users buy data; not everyone has Wi-Fi. |

---

## Capstone scoping and design brief

Split features into **must-have** (the app is pointless without it) and **nice-to-have** (helpful, but the app still solves the problem without it). In the events app the list and the category filter are must-haves; reminders are nice-to-have.

Test for each feature: *does it solve a crucial part of the problem, and can the app work without it?* If the app works without it, it is nice-to-have.

Pick **no more than three must-have features** for the capstone.

The **capstone design brief** contains:
1. Problem statement
2. Target user
3. Three core features
4. Screen flow sketch (paper or a wireframe tool)
5. Inclusive design considerations
6. Build plan for weeks 8 and 9
