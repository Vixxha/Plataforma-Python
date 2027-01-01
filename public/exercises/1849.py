# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, reemplazar cualquier espacio interno por un guion bajo (_), y finalmente verificar si tiene una longitud de al menos 5 caracteres. Si cumple con la longitud, devuelve el string formateado; si no, devuelve la cadena "INVALIDO".
# difficulty: Intermedio
# expected_output: "juan_perez"
# hint: Utiliza métodos de strings como strip(), lower(), replace() y valida la longitud usando len().

# === SOLUTION ===
def formatear_usuario(username):
    limpio = username.strip().lower().replace(" ", "_")
    if len(limpio) >= 5:
        return limpio
    return "INVALIDO"

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez", "Error: el test 1 ha fallado."
    assert formatear_usuario("Ana") == "INVALIDO", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("PYTHON DEVELOPER") == "python_developer", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")