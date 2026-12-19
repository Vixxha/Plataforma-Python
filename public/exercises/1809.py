# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto que representa un nombre de usuario, elimine los espacios en blanco al inicio y al final, reemplace cualquier espacio interno por guiones bajos (_), convierta todo el texto a minúsculas y finalmente asegure que termine con el sufijo "_user". Si el usuario ya termina con ese sufijo, no se debe duplicar.
# difficulty: Intermedio
# expected_output: "juan_perez_user"
# hint: Utiliza los métodos de strings como strip(), replace(), lower(), endswith() y concatena el sufijo solo si es necesario.

# === SOLUTION ===
def formatear_usuario(nombre: str) -> str:
    nombre_limpio = nombre.strip().lower().replace(" ", "_")
    sufijo = "_user"
    if not nombre_limpio.endswith(sufijo):
        nombre_limpio += sufijo
    return nombre_limpio

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez_user", "Error: el test 1 ha fallado."
    assert formatear_usuario("MARIA_GOMEZ_user") == "maria_gomez_user", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("Ana") == "ana_user", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")