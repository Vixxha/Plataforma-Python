# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, reemplazar cualquier espacio interno por guiones bajos (_), y asegurar que el resultado final termine con el sufijo '_guest' solo si la longitud original de la cadena sin espacios era menor a 5 caracteres; en caso contrario, no debe agregar dicho sufijo.
# difficulty: Intermedio
# expected_output: "ana_guest"
# hint: Utiliza métodos de strings como strip(), lower(), replace(), y evalúa la longitud usando len().

# === SOLUTION ===
def formatear_usuario(username):
    cleaned = username.strip().lower().replace(" ", "_")
    if len(username.strip()) < 5:
        return cleaned + "_guest"
    return cleaned

# === TESTS ===
try:
    assert formatear_usuario("  Ana  ") == "ana_guest", "Error: el test 1 ha fallado."
    assert formatear_usuario("Carlos Perez") == "carlos_perez", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("BOB") == "bob_guest", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")