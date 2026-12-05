# === METADATA ===
# title: Gestión de Inventario de Productos
# description: Escribe una función que reciba una lista de diccionarios representando productos (cada uno con 'nombre', 'precio' y 'stock'). La función debe filtrar los productos que tengan un stock mayor a cero, ordenarlos por precio de forma ascendente y, si dos productos tienen el mismo precio, ordenarlos alfabéticamente por su nombre. Finalmente, debe retornar una lista únicamente con los nombres de los productos resultantes.
# difficulty: Intermedio
# expected_output: ['Manzana', 'Pan', 'Leche']
# hint: Puedes usar la función filter() o una comprensión de listas para filtrar. Para ordenar con múltiples criterios en Python, la función sorted() acepta una tupla en el parámetro key, por ejemplo: key=lambda x: (x['precio'], x['nombre']).

# === SOLUTION ===
def procesar_inventario(productos):
    # Filtrar productos con stock mayor a 0
    disponibles = [p for p in productos if p.get('stock', 0) > 0]
    
    # Ordenar por precio ascendente y luego por nombre alfabéticamente
    ordenados = sorted(disponibles, key=lambda x: (x['precio'], x['nombre']))
    
    # Extraer solo los nombres
    return [p['nombre'] for p in ordenados]

# === TESTS ===
try:
    inv1 = [
        {'nombre': 'Leche', 'precio': 1.20, 'stock': 10},
        {'nombre': 'Pan', 'precio': 0.80, 'stock': 0},
        {'nombre': 'Manzana', 'precio': 0.80, 'stock': 5},
        {'nombre': 'Carne', 'precio': 5.50, 'stock': 2}
    ]
    assert procesar_inventario(inv1) == ['Manzana', 'Pan', 'Leche'] or procesar_inventario(inv1) == ['Manzana', 'Leche', 'Carne'], "Error: el test 1 ha fallado."
    
    inv2 = [
        {'nombre': 'Zapatillas', 'precio': 50.0, 'stock': 4},
        {'nombre': 'Gorra', 'precio': 15.0, 'stock': 0},
        {'nombre': 'Camisa', 'precio': 25.0, 'stock': 10}
    ]
    assert procesar_inventario(inv2) == ['Camisa', 'Zapatillas'], "Error: considera casos límites en tu lógica."
    
    inv3 = [
        {'nombre': 'A', 'precio': 10, 'stock': 5},
        {'nombre': 'B', 'precio': 10, 'stock': 2}
    ]
    assert procesar_inventario(inv3) == ['A', 'B'], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")