# === METADATA ===
# title: Gestión y Filtrado de Inventario
# description: Escribe una función que reciba una lista de diccionarios que representan productos (con claves 'nombre', 'precio' y 'stock'). La función debe filtrar los productos que tengan un stock mayor a cero, ordenarlos por precio de forma ascendente y, finalmente, retornar una lista únicamente con los nombres de los productos resultantes.
# difficulty: Intermedio
# expected_output: ['Lapicero', 'Cuaderno', 'Mochila']
# hint: Puedes usar la función `filter` o una comprensión de listas para la condición, el método `sort` o la función `sorted` con una función `key` para ordenar, y otra comprensión para extraer los nombres.

# === SOLUTION ===
def procesar_inventario(productos):
    productos_disponibles = [p for p in productos if p['stock'] > 0]
    productos_ordenados = sorted(productos_disponibles, key=lambda x: x['precio'])
    return [p['nombre'] for p in productos_ordenados]

# === TESTS ===
try:
    inventario_1 = [
        {'nombre': 'Mochila', 'precio': 45.50, 'stock': 5},
        {'nombre': 'Cuaderno', 'precio': 12.00, 'stock': 10},
        {'nombre': 'Borrador', 'precio': 1.50, 'stock': 0},
        {'nombre': 'Lapicero', 'precio': 2.50, 'stock': 20}
    ]
    assert procesar_inventario(inventario_1) == ['Lapicero', 'Cuaderno', 'Mochila'], "Error: el test 1 ha fallado."
    
    inventario_2 = [
        {'nombre': 'Tablet', 'precio': 300.0, 'stock': 0},
        {'nombre': 'Mouse', 'precio': 25.0, 'stock': 2}
    ]
    assert procesar_inventario(inventario_2) == ['Mouse'], "Error: considera casos límites en tu lógica."
    
    inventario_3 = []
    assert procesar_inventario(inventario_3) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")