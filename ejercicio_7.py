def ValidarContrasena(contrasena):
    # primero miro que tenga minimo 8 caracteres, si no, nada que ver
    if len(contrasena) < 8:
        return False
    # reviso si tiene al menos una letra mayuscula
    if not any(char.isupper() for char in contrasena):
        return False
    # reviso si tiene al menos un numero
    if not any(char.isdigit() for char in contrasena):
        return False
    # reviso si tiene al menos un caracter especial de los que puse
    if not any(char in "!@#$%^&*" for char in contrasena):
        return False
    return True  # si paso todas las pruebas, la contrasena es valida

if __name__ == "__main__":
    contras = "Hola1234!"  # una contrasena pa probar
    print(f"la contrasena '{contras}' es valida? {ValidarContrasena(contras)}")  # miro si es valida
