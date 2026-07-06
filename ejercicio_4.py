def NumeroMasGrande(numero):
    maximo = 0  # arranco asumiendo que el mas grande es cero
    for num in numero:  # recorro toda la lista
        if num > maximo:  # si el numero actual es mayor al que tenia guardado
            maximo = num  # actualizo el maximo con ese numero
    return maximo  # devuelvo el numero mas grande que encontre

if __name__ == "__main__":
    numeritos = [3, 6, 1, 7, 8, 9, 5]  # la lista pa buscar el mas grande
    print(f"el numero mas grande es: {NumeroMasGrande(numeritos)}")  # muestro el resultado
