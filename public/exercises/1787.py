# === METADATA ===
# title: Transponer y Filtrar Matriz
# description: Escribe una función que reciba una matriz (lista de listas) de números enteros y devuelva una nueva matriz transpuesta (intercambiando filas por columnas), pero omitiendo aquellos números que sean múltiplos de 3.
# difficulty: Intermedio
# expected_output: [[1, 4], [2, 5]] para la entrada [[1, 2, 3], [4, 5, 6]]
# hint: Recuerda que puedes iterar usando los índices de las columnas y filas, o usar compresión de listas para crear la transpuesta antes de filtrar.

# === SOLUTION ===
def transponer_y_filtrar(matriz):
    if not matriz or not matriz[0]:
        return []
    
    filas = len(matriz)
    columnas = len(matriz[0])
    resultado = []
    
    for c in range(columnas):
        nueva_fila = []
        for f in range(filas):
            valor = matriz[f][c]
            if valor % 3 != 0:
                nueva_fila.append(valor)
        if nueva_fila:
            resultado.append(nueva_fila)
            
    return resultado

# === TESTS ===
try:
    assert transponer_y_filtrar([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5]], "Error: el test 1 ha fallado."
    assert transponer_y_filtrar([[3, 6], [9, 12]]) == [], "Error: considera casos límites en tu lógica."
    assert transponer_y_filtrar([[1, 2], [3, 4], [5, 6]]) == [[1, 5], [2, 4]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")