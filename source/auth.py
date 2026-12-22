"""Lógica de autenticación, separada de la interfaz para poder probarla."""

# Credenciales de ejemplo (solo para pruebas). Cámbialas por las tuyas.
USUARIO_VALIDO = "admin"
CONTRASENA_VALIDA = "1234"


def validar_credenciales(usuario: str, contrasena: str) -> bool:
    """Devuelve True si el usuario y la contraseña son correctos."""
    return usuario.strip() == USUARIO_VALIDO and contrasena == CONTRASENA_VALIDA
