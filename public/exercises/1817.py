# === METADATA ===
# title: Transponer y Filtrar Matriz
# description: Escribe una función que reciba una matriz (lista de listas) de números enteros, calcule su matriz transpuesta (intercambiar filas por columnas) y luego filtre cada fila para conservar únicamente los números pares. Si una fila queda vacía tras el filtrado, se debe omitir en el resultado final.
# difficulty: Intermedio
# expected_output: [[2, 4], [6], [8]]
# hint: Puedes usar list comprehensions para recorrer las columnas y construir la transpuesta, y luego aplicar otra comprensión para filtrar los números pares de cada nueva fila.

# === SOLUTION ===
def transponer_y_filtrar(matriz):
    if not matriz or not matriz[0]:
        return []
    
    filas = len(matriz)
    columnas = len(matriz[0])
    
    # Construir la matriz transpuesta
    transpuesta = [[matriz[f][c] for f in range(filas)] for c in range(columnas)]
    
    # Filtrar números pares y eliminar filas vacías
    resultado = []
    for fila in transpuesta:
        pares = [num for num in fila if num % 2 == 0]
        if pares:
            resultado.append(pares)
            
    return resultado

# === TESTS ===
try:
    assert transponer_y_filtrar([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[4], [2, 6, 8], [6]], "Error: el test 1 ha fallado."
    assert transponer_y_filtrar([[1, 3], [5, 7]]) == [], "Error: considera casos límites en tu lógica."
    assert transponer_y_filtrar([[2, 4], [6, 8]]) == [[2, 6], [4, 8]], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")