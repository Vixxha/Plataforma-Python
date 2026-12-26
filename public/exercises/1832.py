# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba un string con un nombre de usuario, elimine los espacios en blanco al inicio y al final, reemplace cualquier espacio interno por un guion bajo (_), convierta todo el texto a minúsculas y finalmente le añada el sufijo "@sys" al final.
# difficulty: Intermedio
# expected_output: "juan_perez@sys"
# hint: Recuerda usar métodos de strings de Python como strip(), replace(), lower() y la concatenación.

# === SOLUTION ===
def formatear_usuario(nombre):
    nombre_limpio = nombre.strip().lower()
    nombre_formateado = nombre_limpio.replace(" ", "_")
    return nombre_formateado + "@sys"

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez@sys", "Error: el test 1 ha fallado."
    assert formatear_usuario("MARIA GOMEZ") == "maria_gomez@sys", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("  ana   ") == "ana@sys", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")