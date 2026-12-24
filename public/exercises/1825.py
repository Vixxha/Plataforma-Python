# === METADATA ===
# title: Operaciones Básicas en Matrices (Vectores de Vectores)
# description: Escribe una función que reciba una matriz (lista de listas) de números enteros y devuelva una nueva lista con la suma de los elementos de cada fila. Si la matriz está vacía, debe retornar una lista vacía.
# difficulty: Intermedio
# expected_output: [6, 15, 24]
# hint: Puedes recorrer la matriz usando un bucle 'for' o comprensión de listas, aplicando la función 'sum()' a cada fila.

# === SOLUTION ===
def suma_filas_matriz(matriz):
    if not matriz:
        return []
    return [sum(fila) for fila in matriz]

# === TESTS ===
try:
    assert suma_filas_matriz([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [6, 15, 24], "Error: el test 1 ha fallado."
    assert suma_filas_matriz([[10, -2], [0, 0], [5, 5]]) == [8, 0, 10], "Error: considera casos límites en tu lógica."
    assert suma_filas_matriz([]) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")