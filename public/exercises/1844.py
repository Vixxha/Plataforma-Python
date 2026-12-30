# === METADATA ===
# title: Transponer y Filtrar Matriz
# description: Escribe una función que reciba una matriz (lista de listas) de números enteros, calcule su matriz transpuesta (intercambiar filas por columnas) y luego devuelva una lista unidimensional (vector) con todos los elementos de la matriz transpuesta que sean números pares, ordenados de menor a mayor.
# difficulty: Intermedio
# expected_output: [2, 4, 6, 8]
# hint: Primero puedes obtener la transpuesta usando bucles o comprensión de listas, luego recorrerla para extraer los pares y finalmente ordenarlos con sorted().

# === SOLUTION ===
def transponer_y_filtrar_pares(matriz):
    if not matriz or not matriz[0]:
        return []
    
    filas = len(matriz)
    columnas = len(matriz[0])
    
    # Calcular la transpuesta
    transpuesta = [[matriz[f][c] for f in range(filas)] for c in range(columnas)]
    
    # Extraer pares y aplanar
    pares = []
    for fila in transpuesta:
        for val in fila:
            if val % 2 == 0:
                pares.append(val)
                
    return sorted(pares)

# === TESTS ===
try:
    assert transponer_y_filtrar_pares([[1, 2], [3, 4]]) == [2, 4], "Error: el test 1 ha fallado."
    assert transponer_y_filtrar_pares([[1, 2, 3], [4, 5, 6]]) == [2, 4, 6], "Error: considera casos límites en tu lógica."
    assert transponer_y_filtrar_pares([[1, 3], [5, 7]]) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")