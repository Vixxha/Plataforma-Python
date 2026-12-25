# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el texto a minúsculas, reemplazar cualquier espacio interno por un guion bajo ("_"), y finalmente verificar si tiene una longitud de entre 5 y 15 caracteres (inclusive). Si cumple con la longitud, retorna el string formateado; si no, retorna "Inválido".
# difficulty: Intermedio
# expected_output: "juan_perez"
# hint: Utiliza métodos de string como strip(), lower(), replace() y len() para verificar el tamaño.

# === SOLUTION ===
def procesar_nombre_usuario(username):
    limpio = username.strip().lower().replace(" ", "_")
    if 5 <= len(limpio) <= 15:
        return limpio
    return "Inválido"

# === TESTS ===
try:
    assert procesar_nombre_usuario("  Juan Perez  ") == "juan_perez", "Error: el test 1 ha fallado."
    assert procesar_nombre_usuario("Ana") == "Inválido", "Error: considera casos límites en tu lógica."
    assert procesar_nombre_usuario("ProgramadorExpert123") == "Inválido", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")