import flet as ft


def main(page: ft.Page):
    page.title = "Two-View Greeting App"

    # Shared by both views
    name = ""

    name_field = ft.TextField(label="Your name", width=300)

    def close_dialog(e):
        page.pop_dialog()

    empty_name_dialog = ft.AlertDialog(
        title=ft.Text("Name required"),
        content=ft.Text("Please enter your name before continuing."),
        actions=[ft.TextButton("OK", on_click=close_dialog)],
    )

    async def go_to_greeting(e):
        nonlocal name
        if not name_field.value.strip():
            page.show_dialog(empty_name_dialog)
            return
        name = name_field.value.strip()
        await page.push_route("/greeting")

    async def go_home(e):
        await page.push_route("/")

    def home_view():
        return ft.View(
            route="/",
            controls=[
                ft.Text("Welcome to the Greeting App", size=28, weight=ft.FontWeight.BOLD),
                name_field,
                ft.Button("Continue", on_click=go_to_greeting),
            ],
        )

    def greeting_view():
        return ft.View(
            route="/greeting",
            controls=[
                ft.Text(f"Hello, {name}!", size=28, weight=ft.FontWeight.BOLD),
                ft.Button("Back", on_click=go_home),
            ],
        )

    def route_change():
        page.views.clear()
        page.views.append(home_view())
        if page.route == "/greeting":
            page.views.append(greeting_view())
        page.update()

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            await page.push_route(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


if __name__ == "__main__":
    ft.run(main)
