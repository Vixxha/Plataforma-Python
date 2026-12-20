# === METADATA ===
# title: Gestión y Búsqueda de Productos en el Inventario
# description: Escribe una función que reciba una lista de diccionarios que representan productos (cada uno con 'nombre', 'precio' y 'stock'). La función debe filtrar los productos que tengan un stock mayor a cero, ordenarlos de forma ascendente según su precio y, finalmente, buscar y devolver una lista con los nombres de los productos cuyo precio sea menor o igual a un presupuesto máximo dado.
# difficulty: Intermedio
# expected_output: ['Teclado', 'Mouse', 'Audífonos']
# hint: Puedes usar list comprehensions o filter para el filtrado, la función sorted con una función lambda para ordenar, y volver a filtrar para la selección final por precio.

# === SOLUTION ===
def procesar_inventario(productos, presupuesto_max):
    # Filtrar productos con stock mayor a 0
    con_stock = [p for p in productos if p.get('stock', 0) > 0]
    
    # Ordenar por precio de forma ascendente
    ordenados = sorted(con_stock, key=lambda x: x['precio'])
    
    # Filtrar por presupuesto máximo y extraer solo los nombres
    resultado = [p['nombre'] for p in ordenados if p['precio'] <= presupuesto_max]
    
    return resultado

# === TESTS ===
try:
    inv1 = [
        {'nombre': 'Laptop', 'precio': 1200, 'stock': 5},
        {'nombre': 'Mouse', 'precio': 25, 'stock': 10},
        {'nombre': 'Teclado', 'precio': 45, 'stock': 0},
        {'nombre': 'Monitor', 'precio': 300, 'stock': 2}
    ]
    assert procesar_inventario(inv1, 50) == ['Mouse'], "Error: el test 1 ha fallado."
    
    inv2 = [
        {'nombre': 'Audífonos', 'precio': 35, 'stock': 4},
        {'nombre': 'Mouse', 'precio': 20, 'stock': 15},
        {'nombre': 'Teclado', 'precio': 50, 'stock': 8}
    ]
    assert procesar_inventario(inv2, 60) == ['Mouse', 'Audífonos', 'Teclado'], "Error: considera casos límites en tu lógica."
    
    inv3 = [
        {'nombre': 'Tablet', 'precio': 250, 'stock': 0},
        {'nombre': 'Cargador', 'precio': 15, 'stock': 0}
    ]
    assert procesar_inventario(inv3, 100) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")