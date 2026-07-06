def EliminarDuplicados(numero):
    resultado = []  # lista vacia donde voy a ir metiendo los numeros sin repetir
    for num in numero:  # recorro la lista original
        if num not in resultado:  # si el numero no esta ya en la lista resultado
            resultado.append(num)  # lo agrego, asi evito los repetidos
    return resultado  # devuelvo la lista limpia, sin duplicados

if __name__ == "__main__":
    numeritos = [1, 2, 2, 3, 1]  # lista con numeros repetidos
    print(f"sin duplicados: {EliminarDuplicados(numeritos)}")  # muestro la lista sin repetir
