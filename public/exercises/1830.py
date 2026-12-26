# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, reemplazar cualquier espacio interno por guiones bajos ('_') y asegurar que termine con el sufijo '_valido'. Si la cadena está vacía, debe devolver 'inválido'.
# difficulty: Básico
# expected_output: "juan_perez_valido"
# hint: Utiliza métodos de strings como strip(), lower(), replace() y verifica si la cadena no está vacía antes de aplicar el formato.

# === SOLUTION ===
def formatear_usuario(username):
    username_limpio = username.strip()
    if not username_limpio:
        return "inválido"
    
    formateado = username_limpio.lower().replace(" ", "_")
    return formateado + "_valido"

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez_valido", "Error: el test 1 ha fallado."
    assert formatear_usuario("MARIA GOMEZ") == "maria_gomez_valido", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("   ") == "inválido", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")