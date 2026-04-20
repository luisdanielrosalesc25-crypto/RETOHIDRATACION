import flet as ft
from models.user_model import login_user

class LoginView:
    def __init__(self, page: ft.Page, show_register=None):
        self.page = page
        self.show_register = show_register
        self.result_text = ft.Text("", size=16, color=ft.Colors.BLUE_700, text_align=ft.TextAlign.CENTER)

    def build(self):
        titulo = ft.Text(value="Iniciar Sesión", size=30, color=ft.Colors.BLUE_900, weight=ft.FontWeight.BOLD)
        
        self.input_usuario = ft.TextField(label="Correo Electrónico", border_color=ft.Colors.BLUE_400, prefix_icon=ft.icons.Icons.EMAIL, keyboard_type=ft.KeyboardType.EMAIL)
        self.input_password = ft.TextField(label="Contraseña", border_color=ft.Colors.BLUE_400, prefix_icon=ft.icons.Icons.LOCK, password=True, can_reveal_password=True)
        
        boton_ingresar = ft.ElevatedButton(
            content="Ingresar",
            bgcolor=ft.Colors.CYAN_700,
            color=ft.Colors.WHITE,
            width=200,
            on_click=self.login_user,
        )
        
        boton_registro = ft.TextButton(
            content="¿No tienes cuenta? Regístrate aquí",
            icon=ft.icons.Icons.APP_REGISTRATION,
            icon_color=ft.Colors.BLUE_600,
            on_click=self.show_register or (lambda e: None),
        )

        columna_login = ft.Column(
            controls=[titulo, ft.Container(height=20), self.input_usuario, self.input_password, ft.Container(height=20), boton_ingresar, boton_registro, self.result_text],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            width=320,
            spacing=15,
        )
        
        return columna_login

    def login_user(self, e):
        if not self.input_usuario.value or not self.input_password.value:
            self.result_text.value = "Por favor completa correo y contraseña."
            self.page.update()
            return
        else:
            success, message = login_user(self.input_usuario.value, self.input_password.value)
            self.result_text.value = message
            if success:
                # Aquí podríamos cambiar a la vista de hidratación
                # Por ahora, solo mostrar mensaje
                pass
        self.page.update()