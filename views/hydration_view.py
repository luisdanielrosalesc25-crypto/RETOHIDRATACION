import flet as ft

class HydrationView:
    def __init__(self, page: ft.Page):
        self.page = page
        self.glasses = 0

        self.title = ft.Text(
            "HydroBoost",
            size=36,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_900,
        )

        self.count_text = ft.Text(
            "0 vasos",
            size=44,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.CYAN_700,
        )

        self.status_text = ft.Text(
            "Registra cada vaso de agua que tomes.",
            size=18,
            color=ft.Colors.BLUE_GREY_700,
            text_align=ft.TextAlign.CENTER,
        )

        self.message_text = ft.Text(
            "Comienza ahora y mantente hidratado.",
            size=16,
            color=ft.Colors.BLUE_700,
            text_align=ft.TextAlign.CENTER,
        )

        self.progress = ft.ProgressBar(width=300, value=0.0)

        self.add_button = ft.ElevatedButton(
            content="Registrar vaso",
            width=240,
            height=55,
            bgcolor=ft.Colors.CYAN_700,
            color=ft.Colors.WHITE,
            on_click=self.register_glass,
        )

        self.reset_button = ft.TextButton(
            content="Reiniciar día",
            on_click=self.reset_day,
        )

    def register_glass(self, e):
        self.glasses += 1
        self.count_text.value = f"{self.glasses} vaso" if self.glasses == 1 else f"{self.glasses} vasos"
        self.progress.value = min(self.glasses / 8, 1.0)

        if self.glasses >= 8:
            self.status_text.value = "¡Felicidades, lo has conseguido!"
            self.message_text.value = "La hidratación es fundamental. Sigue así."
        else:
            self.status_text.value = "Sigue hidratándote, vas por buen camino."
            self.message_text.value = "Registra otro vaso cuando lo tomes."

        self.page.update()

    def reset_day(self, e):
        self.glasses = 0
        self.count_text.value = "0 vasos"
        self.progress.value = 0.0
        self.status_text.value = "Registra cada vaso de agua que tomes."
        self.message_text.value = "Comienza ahora y mantente hidratado."
        self.page.update()

    def build(self):
        return ft.Column(
            controls=[
                ft.Icon(ft.icons.Icons.WATER_DROP, color=ft.Colors.CYAN_700, size=100),
                self.title,
                self.count_text,
                self.progress,
                ft.Container(height=20),
                self.status_text,
                self.message_text,
                ft.Container(height=30),
                self.add_button,
                self.reset_button,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        )
