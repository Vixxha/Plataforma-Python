# === METADATA ===
# title: Filtrar y Rotar Matriz Cuadrada
# description: Escribe una función que reciba una matriz cuadrada (lista de listas) de números enteros y devuelva una nueva matriz con las filas invertidas (espejo horizontal) y donde todos los números negativos hayan sido reemplazados por 0.
# difficulty: Intermedio
# expected_output: [[0, 5, 0], [7, 0, 9], [0, 2, 4]]
# hint: Puedes recorrer la matriz original, crear una copia o modificar las filas aplicando inversión de listas (rebanado [::-1]) y reemplazando elementos menores a 0 por 0.

# === SOLUTION ===
def transformar_matriz(matriz):
    resultado = []
    for fila in matriz:
        # Invertir la fila y reemplazar negativos por 0
        fila_modificada = [x if x >= 0 else 0 for x in fila[::-1]]
        resultado.append(fila_modificada)
    return resultado

# === TESTS ===
try:
    assert transformar_matriz([[1, -2, 3], [-4, 5, -6], [7, 8, 9]]) == [[3, 0, 1], [0, 5, 0], [9, 8, 7]], "Error: el test 1 ha fallado."
    assert transformar_matriz([[-1, -2], [-3, -4]]) == [[0, 0], [0, 0]], "Error: considera casos límites en tu lógica."
    assert transformar_matriz([[5]]) == [[5]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")