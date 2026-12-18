from auth import validar_credenciales


def test_credenciales_correctas():
    assert validar_credenciales("admin", "1234")


def test_usuario_con_espacios():
    assert validar_credenciales("  admin  ", "1234")


def test_contrasena_incorrecta():
    assert not validar_credenciales("admin", "mal")


def test_usuario_incorrecto():
    assert not validar_credenciales("otro", "1234")


def test_campos_vacios():
    assert not validar_credenciales("", "")
