# === METADATA ===
# title: Filtrar y Multiplicar Vectores
# description: Escribe una función que reciba una lista de números enteros (vector) y un número entero multiplicador. La función debe filtrar los números que sean impares y, posteriormente, multiplicar los números restantes (pares) por el valor dado, devolviendo una nueva lista con los resultados.
# difficulty: Intermedio
# expected_output: [4, 12] (para vector=[1, 2, 3, 4] y multiplicador=2)
# hint: Puedes utilizar una comprensión de listas para verificar si un número es par (`n % 2 == 0`) y aplicar la multiplicación en el mismo paso.

# === SOLUTION ===
def procesar_vector(vector, multiplicador):
    return [n * multiplicador for n in vector if n % 2 == 0]

# === TESTS ===
try:
    assert procesar_vector([1, 2, 3, 4, 5, 6], 2) == [4, 8, 12], "Error: el test 1 ha fallado."
    assert procesar_vector([1, 3, 5, 7], 3) == [], "Error: considera casos límites en tu lógica."
    assert procesar_vector([2, 4, 6], 1) == [2, 4, 6], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")