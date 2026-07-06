class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre  # guardo el nombre del usuario
        self.correo = correo  # guardo el correo del usuario

    def __str__(self):
        # esto es pa cuando impriman el usuario, que muestre algo bonito
        return f"Nombre: {self.nombre}, Correo: {self.correo}"

    def saludar(self):
        # el saludo pa que el usuario se presente
        return f"Hola, mi nombre es {self.nombre}"

if __name__ == "__main__":
    usuario1 = Usuario("Jhon Anderson", "morenopossojhonanderson313@gmail.com")  # creo el usuario con sus datos
    print(usuario1)  # imprimo los datos del usuario
    print(usuario1.saludar())  # el usuario saluda
