# user_model.py - Modelo simple para usuarios

users = {}  # {email: {'name': str, 'age': str, 'password': str}}

def register_user(name, email, age, password):
    if email in users:
        return False, "El correo ya está registrado."
    if len(password) < 6:
        return False, "La contraseña debe tener al menos 6 caracteres."
    users[email] = {
        'name': name,
        'age': age,
        'password': password
    }
    return True, f"¡Registro exitoso, {name}!"

def login_user(email, password):
    if email not in users:
        return False, "Usuario no encontrado."
    if users[email]['password'] != password:
        return False, "Contraseña incorrecta."
    return True, users[email]['name']
