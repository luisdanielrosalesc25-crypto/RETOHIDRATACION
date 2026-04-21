import os

import flet as ft
from views.hydration_view import HydrationView
from views.login_view import LoginView
from views.register_view import RegisterView

def main(page: ft.Page):
    page.title = "HydroBoost"
    page.window_width = 400
    page.window_height = 700
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    content = ft.Column(
        controls=[],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0,
    )

    def show_hydration(e):
        content.controls.clear()
        content.controls.append(hydration_view.build())
        page.update()

    def show_register(e):
        content.controls.clear()
        content.controls.append(register_view.build())
        page.update()

    def show_login(e):
        content.controls.clear()
        content.controls.append(login_view.build())
        page.update()

    hydration_view = HydrationView(page)
    login_view = LoginView(page, show_register)
    register_view = RegisterView(page, show_login)

    tabs = ft.Row(
        controls=[
            ft.ElevatedButton(
                content="Hidratación",
                bgcolor=ft.Colors.CYAN_700,
                color=ft.Colors.WHITE,
                on_click=show_hydration,
                width=170,
            ),
            ft.ElevatedButton(
                content="Registro",
                bgcolor=ft.Colors.BLUE_900,
                color=ft.Colors.WHITE,
                on_click=show_register,
                width=120,
            ),
            ft.ElevatedButton(
                content="Iniciar sesión",
                bgcolor=ft.Colors.BLUE_700,
                color=ft.Colors.WHITE,
                on_click=show_login,
                width=120,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=10,
    )

    page.add(tabs, ft.Divider(height=1, color=ft.Colors.BLUE_GREY_100), content)
    show_hydration(None)

    if __name__ == "__main__":
     ft.app(
        target=main,
        assets_dir="assets",
        host="0.0.0.0",
        view=None,
        port=int(os.getenv("PORT", 8080))
        )



ft.run(main)