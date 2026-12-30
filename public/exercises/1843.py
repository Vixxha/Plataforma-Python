# === METADATA ===
# title: Filtrar, Ordenar y Buscar Productos
# description: Escribe una función que reciba una lista de diccionarios con información de productos (nombre y precio). La función debe filtrar aquellos productos que cuesten menos o igual a un presupuesto dado, ordenarlos de menor a mayor precio (y alfabéticamente por nombre en caso de empate) y finalmente devolver una lista únicamente con los nombres de los productos resultantes.
# difficulty: Intermedio
# expected_output: ['Lapicero', 'Cuaderno', 'Mochila']
# hint: Puedes usar el método .sort() o la función sorted() pasando una clave (key) compuesta por una tupla: (precio, nombre).

# === SOLUTION ===
def procesar_productos(productos, presupuesto):
    # Filtrar productos dentro del presupuesto
    filtrados = [p for p in productos if p["precio"] <= presupuesto]
    
    # Ordenar por precio ascendente y luego por nombre alfabéticamente
    ordenados = sorted(filtrados, key=lambda x: (x["precio"], x["nombre"]))
    
    # Extraer solo los nombres
    resultado = [p["nombre"] for p in ordenados]
    
    return resultado

# === TESTS ===
try:
    inventario = [
        {"nombre": "Mochila", "precio": 25.50},
        {"nombre": "Cuaderno", "precio": 15.00},
        {"nombre": "Lapicero", "precio": 2.50},
        {"nombre": "Laptop", "precio": 800.00},
        {"nombre": "Carpeta", "precio": 15.00}
    ]
    
    assert procesar_productos(inventario, 20.00) == ['Lapicero', 'Carpeta', 'Cuaderno'], "Error: el test 1 ha fallado."
    assert procesar_productos(inventario, 2.00) == [], "Error: considera casos límites en tu lógica."
    assert procesar_productos(inventario, 1000.00) == ['Lapicero', 'Carpeta', 'Cuaderno', 'Mochila', 'Laptop'], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")