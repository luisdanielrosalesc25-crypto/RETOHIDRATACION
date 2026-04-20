import flet as ft
from models.user_model import register_user

class RegisterView:
    def __init__(self, page: ft.Page, show_login=None):
        self.page = page
        self.show_login = show_login

    def build(self):
        # 1. Título con estilo
        titulo = ft.Text(
            value="Crear Cuenta", 
            size=30, 
            color=ft.Colors.BLUE_900, 
            weight=ft.FontWeight.BOLD
        )
        
        subtitulo = ft.Text(
            value="¡Únete al reto de la hidratación!",
            size=16,
            color=ft.Colors.BLUE_GREY_700
        )

        # 2. Campos de entrada de datos
        input_nombre = ft.TextField(
            label="Nombre Completo",
            prefix_icon=ft.icons.Icons.PERSON_OUTLINE,
            border_color=ft.Colors.BLUE_400,
            hint_text="Ej. Ana Rodríguez"
        )

        input_correo = ft.TextField(
            label="Correo Electrónico",
            prefix_icon=ft.icons.Icons.EMAIL_OUTLINED,
            border_color=ft.Colors.BLUE_400,
            keyboard_type=ft.KeyboardType.EMAIL,
            hint_text="ejemplo@correo.com"
        )

        input_edad = ft.TextField(
            label="Edad",
            prefix_icon=ft.icons.Icons.CAKE_OUTLINED,
            border_color=ft.Colors.BLUE_400,
            keyboard_type=ft.KeyboardType.NUMBER,
            width=150 # La edad no necesita tanto espacio
        )

        input_password = ft.TextField(
            label="Contraseña",
            prefix_icon=ft.icons.Icons.LOCK,
            border_color=ft.Colors.BLUE_400,
            password=True,
            can_reveal_password=True,
            hint_text="Mínimo 6 caracteres"
        )
        self.result_text = ft.Text(
            "",
            size=16,
            color=ft.Colors.BLUE_700,
            text_align=ft.TextAlign.CENTER,
        )

        boton_registrar = ft.ElevatedButton(
            content="Finalizar Registro",
            bgcolor=ft.Colors.CYAN_700,
            color=ft.Colors.WHITE,
            width=250,
            height=50,
            on_click=lambda _: self.register_user(input_nombre, input_correo, input_edad, input_password),
        )

        boton_regresar = ft.TextButton(
            content="¿Ya tienes cuenta? Inicia sesión",
            on_click=self.show_login or (lambda e: None),
        )

        # 4. Organización visual (Layout)
        # Usamos una columna para apilar todo verticalmente
        registro_container = ft.Column(
            controls=[
                titulo,
                subtitulo,
                ft.Container(height=10), # Espaciador
                input_nombre,
                input_correo,
                input_edad,
                input_password,
                ft.Container(height=20), # Espaciador
                boton_registrar,
                boton_regresar,
                self.result_text,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        )

        return registro_container

    def register_user(self, input_nombre, input_correo, input_edad, input_password):
        if not input_nombre.value or not input_correo.value or not input_edad.value or not input_password.value:
            self.result_text.value = "Por favor completa todos los campos."
            self.page.update()
            return

        success, message = register_user(input_nombre.value, input_correo.value, input_edad.value, input_password.value)
        self.result_text.value = message
        if success:
            # Limpiar campos después de registro exitoso
            input_nombre.value = ""
            input_correo.value = ""
            input_edad.value = ""
            input_password.value = ""
        self.page.update()
