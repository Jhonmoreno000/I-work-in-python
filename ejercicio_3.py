def ContarVocales(texto):
    vocales = "aeiou"  # las vocales en español, sin la y porque no cuenta
    contador = 0  # empieza el contador desde cero
    for letra in texto:  # recorre letra por letra el texto que le mande
        if letra in vocales:  # si la letra esta dentro de las vocales
            contador += 1  # le suma uno al contador
    return contador  # devuelve cuantas vocales encontro

if __name__ == "__main__":
    texto = "Hola bro, como vas?"  # el texto pa probar
    print(f"el texto: '{texto}'")  # muestro el texto original
    print(f"tiene {ContarVocales(texto)} vocales")  # muestro cuantas vocales tiene
