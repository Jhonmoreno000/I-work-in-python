def SumarDeNumeros(numero):
    suma = 0  # aca empieza la suma en cero, obvio
    for num in numero:  # recorre toitica la lista que le meta
        suma += num  # va sumando uno por uno, como cuando echa gasolina
    return suma  # devuelve el total, listo

if __name__ == "__main__":
    numeritos = [2, 4, 6, 7, 12, 44, 22]  # la lista de numeros a sumar
    print(f"la suma de los numeros es: {SumarDeNumeros(numeritos)}")  # muestra el resultado
