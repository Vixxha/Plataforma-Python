# === METADATA ===
# title: Filtrar y Ordenar Productos por Precio
# description: Escribe una función que reciba una lista de diccionarios que representan productos (con claves 'nombre' y 'precio'), un precio máximo para filtrar, y devuelva una nueva lista con los productos cuyo precio sea menor o igual al máximo, ordenados de forma ascendente según su precio. Si dos productos tienen el mismo precio, mantén el orden original o altéfarnalos por nombre.
# difficulty: Intermedio
# expected_output: [{'nombre': 'Teclado', 'precio': 45}, {'nombre': 'Mouse', 'precio': 25}]
# hint: Puedes usar list comprehensions o la función filter para la selección, y la función sorted() junto con una función lambda para el criterio de ordenamiento.

# === SOLUTION ===
def filtrar_y_ordenar_productos(productos, precio_maximo):
    productos_filtrados = [p for p in productos if p['precio'] <= precio_maximo]
    return sorted(productos_filtrados, key=lambda x: x['precio'])

# === TESTS ===
try:
    catalogo = [
        {"nombre": "Monitor", "precio": 200},
        {"nombre": "Mouse", "precio": 25},
        {"nombre": "Teclado", "precio": 45},
        {"nombre": "Audífonos", "precio": 60}
    ]
    
    res1 = [
        {"nombre": "Mouse", "precio": 25},
        {"nombre": "Teclado", "precio": 45},
        {"nombre": "Audífonos", "precio": 60}
    ]
    
    res2 = [
        {"nombre": "Mouse", "precio": 25}
    ]

    assert filtrar_y_ordenar_productos(catalogo, 60) == res1, "Error: el test 1 ha fallado."
    assert filtrar_y_ordenar_productos(catalogo, 30) == res2, "Error: considera casos límites en tu lógica."
    assert filtrar_y_ordenar_productos(catalogo, 10) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")