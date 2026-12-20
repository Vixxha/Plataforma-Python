# === METADATA ===
# title: Gestión y Búsqueda de Productos en Inventario
# description: Escribe una función que reciba una lista de diccionarios (productos, cada uno con 'nombre', 'precio' y 'stock'), filtre aquellos productos cuyo stock sea mayor a 0, los ordene por su precio de forma ascendente, y finalmente busque y devuelva una lista con los nombres de los productos cuyo precio sea menor o igual a un presupuesto máximo dado.
# difficulty: Intermedio
# expected_output: ['Camisa', 'Pantalón', 'Zapatos']
# hint: Puedes usar listas por comprensión o las funciones `filter` y `sorted` de Python para procesar los datos paso a paso.

# === SOLUTION ===
def procesar_inventario(productos, presupuesto_max):
    # Filtrar productos con stock mayor a 0
    en_stock = [p for p in productos if p['stock'] > 0]
    
    # Ordenar por precio de forma ascendente
    ordenados = sorted(en_stock, key=lambda x: x['precio'])
    
    # Filtrar por presupuesto máximo y extraer solo los nombres
    resultado = [p['nombre'] for p in ordenados if p['precio'] <= presupuesto_max]
    
    return resultado

# === TESTS ===
try:
    inventario_prueba = [
        {'nombre': 'Zapatos', 'precio': 45.5, 'stock': 10},
        {'nombre': 'Gorra', 'precio': 15.0, 'stock': 0},
        {'nombre': 'Camisa', 'precio': 25.0, 'stock': 5},
        {'nombre': 'Pantalón', 'precio': 35.0, 'stock': 2},
        {'nombre': 'Reloj', 'precio': 120.0, 'stock': 4}
    ]
    
    assert procesar_inventario(inventario_prueba, 40.0) == ['Camisa', 'Pantalón', 'Zapatos'], "Error: el test 1 ha fallado."
    assert procesar_inventario(inventario_prueba, 20.0) == [], "Error: considera casos límites en tu lógica."
    assert procesar_inventario(inventario_prueba, 150.0) == ['Camisa', 'Pantalón', 'Zapatos', 'Reloj'], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")