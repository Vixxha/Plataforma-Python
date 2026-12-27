# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena con el nombre de usuario de una red social. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el nombre a minúsculas, reemplazar cualquier espacio interno por un guion bajo ("_") y asegurarse de que termine con el sufijo "_verified" solo si la longitud total del nombre limpio supera los 10 caracteres (si ya lo tiene, no debe duplicarlo). De lo contrario, se queda tal cual.
# difficulty: Intermedio
# expected_output: "juan_perez_verified"
# hint: Utiliza métodos de strings como strip(), lower(), replace() y verifica la longitud con len().

# === SOLUTION ===
def formatear_usuario(usuario):
    usuario_limpio = usuario.strip().lower().replace(" ", "_")
    if len(usuario_limpio) > 10 and not usuario_limpio.endswith("_verified"):
        usuario_limpio += "_verified"
    return usuario_limpio

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez_verified", "Error: el test 1 ha fallado."
    assert formatear_usuario("Ana") == "ana", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("Maria Gomez Lopez") == "maria_gomez_lopez_verified", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")