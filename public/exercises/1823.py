# === METADATA ===
# title: Filtrar, Ordenar y Buscar Productos
# description: Escribe una función que reciba una lista de diccionarios con información de productos (nombre y precio), filtre aquellos cuyo precio sea menor o igual a un presupuesto máximo, ordene los productos resultantes de forma ascendente según su precio (y alfabéticamente por nombre en caso de empate), y finalmente devuelva una lista únicamente con los nombres de los productos filtrados y ordenados.
# difficulty: Intermedio
# expected_output: ['Manzana', 'Pan', 'Leche']
# hint: Puedes usar list comprehensions o filter para la búsqueda, el método sort() o sorted() con claves múltiples (tuplas) para ordenar, y otra comprensión de lista para extraer solo los nombres.

# === SOLUTION ===
def procesar_productos(productos, presupuesto_maximo):
    filtrados = [p for p in productos if p['precio'] <= presupuesto_maximo]
    ordenados = sorted(filtrados, key=lambda x: (x['precio'], x['nombre']))
    return [p['nombre'] for p in ordenados]

# === TESTS ===
try:
    catalogo = [
        {"nombre": "Queso", "precio": 15.0},
        {"nombre": "Pan", "precio": 2.5},
        {"nombre": "Leche", "precio": 3.0},
        {"nombre": "Manzana", "precio": 2.5},
        {"nombre": "Carne", "precio": 25.0}
    ]
    
    assert procesar_productos(catalogo, 5.0) == ['Manzana', 'Pan', 'Leche'], "Error: el test 1 ha fallado."
    assert procesar_productos(catalogo, 2.0) == [], "Error: considera casos límites en tu lógica."
    assert procesar_productos(catalogo, 30.0) == ['Manzana', 'Pan', 'Leche', 'Queso', 'Carne'], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")