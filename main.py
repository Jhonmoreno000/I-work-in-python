# main: aca se ejecutan tooos los ejercicios de una sola
from ejercicio_1 import SumarDeNumeros
from ejercicio_2 import Par_O_impar
from ejercicio_3 import ContarVocales
from ejercicio_4 import NumeroMasGrande
from ejercicio_5 import EliminarDuplicados
from ejercicio_6 import Usuario
from ejercicio_7 import ValidarContrasena
from ejercicio_8 import CamelCase

print("Ejercicio 1 - Suma de numeros")
numeritos = [2, 4, 6, 7, 12, 44, 22]
print(f"la suma es: {SumarDeNumeros(numeritos)}")

print("\nEjercicio 2 - Par o impar")
for n in [5, 2, 11, -19]:
    print(f"el {n} es {Par_O_impar(n)}")

print("\nEjercicio 3 - Contar vocales")
texto = "Hola bro, como vas?"
print(f"'{texto}' -> {ContarVocales(texto)} vocales")

print("\nEjercicio 4 - Numero mas grande")
numeritos2 = [3, 6, 1, 7, 8, 9, 5]
print(f"el mayor es: {NumeroMasGrande(numeritos2)}")

print("\nEjercicio 5 - Eliminar duplicados")
numeritos3 = [1, 2, 2, 3, 1]
print(f"original: {numeritos3}")
print(f"sin dups: {EliminarDuplicados(numeritos3)}")

print("\nEjercicio 6 - Clase Usuario")
usuario1 = Usuario("Jhon Anderson", "morenopossojhonanderson313@gmail.com")
print(usuario1)
print(usuario1.saludar())

print("\nEjercicio 7 - Validar contrasena")
contras = "Hola1234!"
print(f"'{contras}' es valida? {ValidarContrasena(contras)}")

print("\nEjercicio 8 - CamelCase")
texto2 = "hola mundo desde medallo"
print(f"'{texto2}' -> {CamelCase(texto2)}")
