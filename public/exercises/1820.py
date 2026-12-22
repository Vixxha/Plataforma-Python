# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el texto a minúsculas, reemplazar cualquier espacio interno por un guion bajo ("_"), y finalmente verificar si la longitud del resultado está entre 4 y 15 caracteres (inclusive). Si cumple con la longitud, devuelve el string formateado; si no, devuelve un mensaje de error que sea exactamente "Longitud inválida".
# difficulty: Intermedio
# expected_output: "juan_perez"
# hint: Recuerda usar métodos de strings como strip(), lower(), replace() y len() para evaluar la condición.

# === SOLUTION ===
def formatear_usuario(username):
    limpio = username.strip().lower().replace(" ", "_")
    if 4 <= len(limpio) <= 15:
        return limpio
    return "Longitud inválida"

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez", "Error: el test 1 ha fallado."
    assert formatear_usuario("Ana") == "Longitud inválida", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("ProgramadorExpert123") == "longitud inválida", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")