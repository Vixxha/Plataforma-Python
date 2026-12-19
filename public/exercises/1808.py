# === METADATA ===
# title: Filtrar, Ordenar y Buscar Productos
# description: Escribe una función que reciba una lista de diccionarios representando productos (con claves 'nombre' y 'precio'), filtre aquellos cuyo precio sea menor o igual a un límite dado, ordene los resultados de forma ascendente según su precio (y alfabéticamente por nombre en caso de empate), y finalmente devuelva una lista únicamente con los nombres de los productos resultantes.
# difficulty: Intermedio
# expected_output: ['Teclado', 'Mouse', 'Monitor']
# hint: Puedes usar la función filter (o una list comprehension), la función sorted con una clave múltiple usando una tupla, y una comprensión final para extraer los nombres.

# === SOLUTION ===
def filtrar_ordenar_productos(productos, precio_limite):
    filtrados = [p for p in productos if p['precio'] <= precio_limite]
    ordenados = sorted(filtrados, key=lambda x: (x['precio'], x['nombre']))
    return [p['nombre'] for p in ordenados]

# === TESTS ===
try:
    prods = [
        {'nombre': 'Laptop', 'precio': 1200},
        {'nombre': 'Monitor', 'precio': 300},
        {'nombre': 'Mouse', 'precio': 50},
        {'nombre': 'Teclado', 'precio': 50},
        {'nombre': 'Audífonos', 'precio': 80}
    ]
    
    assert filtrar_ordenar_productos(prods, 100) == ['Mouse', 'Teclado', 'Audífonos'], "Error: el test 1 ha fallado."
    assert filtrar_ordenar_productos(prods, 400) == ['Mouse', 'Teclado', 'Audífonos', 'Monitor'], "Error: considera casos límites en tu lógica."
    assert filtrar_ordenar_productos(prods, 20) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")