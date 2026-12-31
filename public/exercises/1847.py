# === METADATA ===
# title: Matriz Transpuesta
# description: Escribe una función que reciba una matriz (lista de listas) representada como un vector bidimensional de dimensiones n x m y devuelva su matriz transpuesta (donde las filas se convierten en columnas y viceversa).
# difficulty: Intermedio
# expected_output: [[1, 4], [2, 5], [3, 6]]
# hint: Puedes utilizar listas por comprensión anidadas o recorrer los índices de columnas y filas iterativamente.

# === SOLUTION ===
def matriz_transpuesta(matriz):
    if not matriz or not matriz[0]:
        return []
    filas = len(matriz)
    columnas = len(matriz[0])
    return [[matriz[i][j] for i in range(filas)] for j in range(columnas)]

# === TESTS ===
try:
    assert matriz_transpuesta([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]], "Error: el test 1 ha fallado."
    assert matriz_transpuesta([[1, 2], [3, 4]]) == [[1, 3], [2, 4]], "Error: considera casos límites en tu lógica."
    assert matriz_transpuesta([[5]]) == [[5]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")