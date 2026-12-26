# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, y reemplazar cualquier espacio interno por un guion bajo (_). Si la cadena está vacía o solo contiene espacios, debe retornar "inválido".
# difficulty: Intermedio
# expected_output: "juan_perez_dev"
# hint: Utiliza los métodos de strings de Python como strip(), lower() y replace(), además de verificar si la cadena resultante queda vacía.

# === SOLUTION ===
def formatear_usuario(username):
    if not isinstance(username, str):
        return "inválido"
    
    limpio = username.strip().lower()
    
    if not limpio:
        return "inválido"
    
    return limpio.replace(" ", "_")

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez Dev  ") == "juan_perez_dev", "Error: el test 1 ha fallado."
    assert formatear_usuario("   ") == "inválido", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("MARIA GOMEZ") == "maria_gomez", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")