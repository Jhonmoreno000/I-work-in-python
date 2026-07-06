def Par_O_impar(num):
    if num % 2 == 0:  # si el numero es divisible por 2, osea que el residuo da cero
        return "par"  # entonce es par, asi de facil
    else:  # si no se pudo dividir exacto
        return "impar"  # pues es impar, no hay de otra

if __name__ == "__main__":
    for n in [5, 2, 11, -19]:  # prueba con esta lista de numeros
        print(f"el {n} es {Par_O_impar(n)}")  # imprimo cada uno y miro si es par o impar
