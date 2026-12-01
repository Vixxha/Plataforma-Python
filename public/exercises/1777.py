# === METADATA ===
# title: Filtrar y Trasponer Matriz
# description: Escribe una función que reciba una matriz cuadrada (lista de listas) de números enteros. La función debe primero eliminar todas las filas donde la suma de sus elementos sea un número par, y luego retornar la matriz resultante pero transpuesta (intercambiando filas por columnas).
# difficulty: Intermedio
# expected_output: [[1, 5], [3, 7]]
# hint: Primero calcula la suma de cada fila para decidir cuáles conservar. Luego, recuerda que para transponer una matriz puedes usar comprensión de listas recorriendo los índices de las columnas.

# === SOLUTION ===
def filtrar_y_trasponer(matriz):
    if not matriz:
        return []
    
    # Filtrar filas cuya suma sea impar
    filas_filtradas = [fila for fila in matriz if sum(fila) % 2 != 0]
    
    if not filas_filtradas:
        return []
    
    # Transponer la matriz filtrada
    transpuesta = [[filas_filtradas[j][i] for j in range(len(filas_filtradas))] for i in range(len(filas_filtradas[0]))]
    
    return transpuesta

# === TESTS ===
try:
    assert filtrar_y_trasponer([[1, 2], [3, 4]]) == [[1, 3], [2, 4]], "Error: el test 1 ha fallado."
    assert filtrar_y_trasponer([[2, 2], [4, 4]]) == [], "Error: considera casos límites en tu lógica."
    assert filtrar_y_trasponer([[1, 1, 1], [2, 2, 2], [3, 1, 1]]) == [[1, 5], [1, 5], [1, 5]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")