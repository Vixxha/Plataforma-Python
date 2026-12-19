# === METADATA ===
# title: Gestión de Inventario: Filtrar, Ordenar y Buscar
# description: Escribe una función que reciba una lista de diccionarios que representan productos (con claves 'nombre', 'precio' y 'stock'). La función debe filtrar aquellos productos cuyo stock sea mayor o igual a un valor mínimo, ordenarlos de forma descendente según su precio y, finalmente, retornar una lista únicamente con los nombres de los productos resultantes.
# difficulty: Intermedio
# expected_output: ['Laptop', 'Mouse']
# hint: Puedes usar list comprehensions o filter para el filtrado, la función sorted() con una función lambda como 'key' para ordenar, y otra comprensión de lista para extraer solo los nombres.

# === SOLUTION ===
def procesar_inventario(productos, stock_minimo):
    filtrados = [p for p in productos if p['stock'] >= stock_minimo]
    ordenados = sorted(filtrados, key=lambda x: x['precio'], reverse=True)
    return [p['nombre'] for p in ordenados]

# === TESTS ===
try:
    inv1 = [
        {'nombre': 'Teclado', 'precio': 45.0, 'stock': 10},
        {'nombre': 'Laptop', 'precio': 1200.0, 'stock': 3},
        {'nombre': 'Mouse', 'precio': 25.0, 'stock': 15},
        {'nombre': 'Monitor', 'precio': 300.0, 'stock': 2}
    ]
    
    assert procesar_inventario(inv1, 5) == ['Teclado', 'Mouse'], "Error: el test 1 ha fallado."
    assert procesar_inventario(inv1, 100) == [], "Error: considera casos límites en tu lógica."
    assert procesar_inventario(inv1, 1) == ['Laptop', 'Monitor', 'Teclado', 'Mouse'], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")