import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"

    name_field = ft.TextField(label="Your name", width=300)
    greeting = ft.Text(size=24, weight=ft.FontWeight.BOLD)

    def greet(e):
        greeting.value = f"Hello, {name_field.value}!"
        page.update()

    greet_button = ft.ElevatedButton(text="Greet Me", on_click=greet)

    page.add(
        ft.Column(
            controls=[name_field, greet_button, greeting],
        )
    )


ft.app(target=main)
