# === METADATA ===
# title: Validador y Formateador de Nombres de Usuario
# description: Escribe una función que reciba una cadena de texto representando un nombre de usuario. La función debe limpiar los espacios en blanco al inicio y al final, convertir todo el texto a minúsculas, reemplazar cualquier espacio interno por guiones bajos ('_'), y verificar que su longitud final sea de al menos 5 caracteres y no supere los 15. Si cumple con los requisitos, devuelve el string formateado; si no, devuelve un mensaje de error "Nombre inválido".
# difficulty: Intermedio
# expected_output: "juan_perez"
# hint: Utiliza métodos de strings como strip(), lower(), replace() y verifica la longitud con len().

# === SOLUTION ===
def formatear_usuario(nombre):
    if not isinstance(nombre, str):
        return "Nombre inválido"
    
    nombre_limpio = nombre.strip().lower().replace(" ", "_")
    
    if 5 <= len(nombre_limpio) <= 15:
        return nombre_limpio
    
    return "Nombre inválido"

# === TESTS ===
try:
    assert formatear_usuario("  Juan Perez  ") == "juan_perez", "Error: el test 1 ha fallado."
    assert formatear_usuario("Ana") == "Nombre inválido", "Error: considera casos límites en tu lógica."
    assert formatear_usuario("  Maria_Jose  ") == "maria_jose", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")