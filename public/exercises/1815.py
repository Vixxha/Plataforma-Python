# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe eliminar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, reemplazar cualquier espacio interno por un guion bajo ("_"), y asegurar que termine con el sufijo "_user" (si ya lo tiene, no debe duplicarlo).
# difficulty: Intermedio
# expected_output: "ana_gomez_user"
# hint: Utiliza los métodos de string en Python como strip(), lower(), replace(), y verifica si la cadena ya termina con el sufijo usando endswith().

# === SOLUTION ===
def formatear_usuario(nombre):
    nombre_limpio = nombre.strip().lower().replace(" ", "_")
    sufijo = "_user"
    if not nombre_limpio.endswith(sufijo):
        nombre_limpio += sufijo
    return nombre_limpio

# === TESTS ===
try:
    assert formatear_usuario("  Ana Gomez  ") == "ana_gomez_user", "Error: el test 1 ha fallado."
    assert formatear_usuario("CARLOS PEREZ_user") == "carlos_perez_user", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("maria") == "maria_user", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")