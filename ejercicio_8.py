def CamelCase(texto):
    palabras = texto.split()  # parto el texto por los espacios, queda una lista de palabras
    resultado = ""  # cadena vacia pa ir armando el resultado
    for palabra in palabras:  # recorro cada palabra
        # cojo la primera letra y la pongo en mayuscula, y el resto en minuscula
        resultado += palabra[0].upper() + palabra[1:].lower()
    return resultado  # devuelvo el texto todo junto en CamelCase

if __name__ == "__main__":
    texto = "hola mundo desde medallo"  # texto de prueba
    print(f"en CamelCase: {CamelCase(texto)}")  # muestro como queda en CamelCase
