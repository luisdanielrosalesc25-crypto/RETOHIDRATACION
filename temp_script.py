import re

with open('views/login_view.py', 'r', encoding='utf-8') as f:
    content = f.read()

new_method = '''    def login_user(self, e):
        if not self.input_usuario.value or not self.input_password.value:
            self.result_text.value = "Por favor completa correo y contraseña."
            self.page.update()
            return

        success, message = login_user(self.input_usuario.value, self.input_password.value)
        self.result_text.value = message
        if success:
            # Aquí podríamos cambiar a la vista de hidratación
            # Por ahora, solo mostrar mensaje
            pass
        self.page.update()'''

content = re.sub(r'def login_user\(self, e\):.*?self\.page\.update\(\)', new_method, content, flags=re.DOTALL)

with open('views/login_view.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('login_view.py updated')