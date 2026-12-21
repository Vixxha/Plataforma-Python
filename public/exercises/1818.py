# === METADATA ===
# title: Transponer y Filtrar Matriz
# description: Escribe una función que reciba una matriz (lista de listas) de números enteros y devuelva una nueva matriz transpuesta (intercambiando filas por columnas), pero omitiendo aquellos valores que sean múltiplos de 3.
# difficulty: Intermedio
# expected_output: [[1, 4], [2, 5]]
# hint: Puedes usar la función zip() para transponer la matriz y luego aplicar comprensión de listas para filtrar los elementos.

# === SOLUTION ===
def transponer_y_filtrar(matriz):
    if not matriz or not matriz[0]:
        return []
    
    # Transponer usando zip(*matriz) y filtrar múltiplos de 3
    transpuesta = [[elem for elem in fila if elem % 3 != 0] for fila in zip(*matriz)]
    
    # Filtrar filas vacías si todas fueron eliminadas
    return [fila for fila in transpuesta if len(fila) > 0]

# === TESTS ===
try:
    assert transponer_y_filtrar([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5]], "Error: el test 1 ha fallado."
    assert transponer_y_filtrar([[3, 6], [9, 12]]) == [], "Error: considera casos límites en tu lógica."
    assert transponer_y_filtrar([[1, 2], [3, 4], [5, 6]]) == [[1, 5], [2, 4]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")