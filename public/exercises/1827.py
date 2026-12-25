# === METADATA ===
# title: Gestión y Búsqueda de Productos en Inventario
# description: Escribe una función que reciba una lista de diccionarios que representan productos (con claves 'nombre', 'precio' y 'stock'). La función debe filtrar los productos cuyo stock sea mayor a 0, ordenarlos de forma ascendente según su precio y, finalmente, devolver una lista con los nombres de los primeros 'n' productos más baratos que cumplan con la condición.
# difficulty: Intermedio
# expected_output: ['Teclado', 'Mouse', 'Monitor']
# hint: Puedes usar list comprehensions o filter para el filtrado, la función sorted() con una función lambda para ordenar por precio, y slicing para limitar la cantidad de resultados.

# === SOLUTION ===
def procesar_inventario(productos, n):
    filtrados = [p for p in productos if p.get('stock', 0) > 0]
    ordenados = sorted(filtrados, key=lambda x: x['precio'])
    resultado = [p['nombre'] for p in ordenados[:n]]
    return resultado

# === TESTS ===
try:
    inv1 = [
        {"nombre": "Monitor", "precio": 150.0, "stock": 5},
        {"nombre": "Mouse", "precio": 25.0, "stock": 10},
        {"nombre": "Teclado", "precio": 45.0, "stock": 0},
        {"nombre": "Laptop", "precio": 800.0, "stock": 2},
        {"nombre": "Audífonos", "precio": 30.0, "stock": 8}
    ]
    
    assert procesar_inventario(inv1, 2) == ["Mouse", "Audífonos"], "Error: el test 1 ha fallado."
    assert procesar_inventario(inv1, 3) == ["Mouse", "Audífonos", "Monitor"], "Error: considera casos límites en tu lógica."
    assert procesar_inventario([], 2) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")