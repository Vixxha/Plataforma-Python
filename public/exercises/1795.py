# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el texto a minúsculas, reemplazar cualquier espacio interno por guiones bajos ('_') y asegurar que termine con el sufijo '_valido' si no lo tiene ya.
# difficulty: Intermedio
# expected_output: "juan_perez_valido"
# hint: Utiliza métodos de strings como strip(), lower(), replace(), y verifica el final de la cadena conendswith().

# === SOLUTION ===
def formatear_usuario(nombre):
    nombre_limpio = nombre.strip().lower().replace(" ", "_")
    if not nombre_limpio.endswith("_valido"):
        nombre_limpio += "_valido"
    return nombre_limpio

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez_valido", "Error: el test 1 ha fallado."
    assert formatear_usuario("MARIA GOMEZ _valido") == "maria_gomez__valido_valido", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("ADMIN") == "admin_valido", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")