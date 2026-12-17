# === METADATA ===
# title: Validador de Nombres de Usuario y Generador de Iniciales
# description: Escribe una función que tome el nombre completo de un usuario, valide que tenga al menos dos palabras y devuelva un string con las iniciales en mayúsculas separadas por un punto (por ejemplo, "Juan Perez Gomez" -> "J.P.G."). Si el string de entrada está vacío o tiene una sola palabra, debe retornar "Nombre inválido".
# difficulty: Intermedio
# expected_output: "J.P.G."
# hint: Puedes usar el método .split() para separar el nombre en palabras, y verificar la cantidad de elementos antes de procesar las iniciales.

# === SOLUTION ===
def procesar_iniciales(nombre_completo):
    if not nombre_completo or not isinstance(nombre_completo, str):
        return "Nombre inválido"
    
    palabras = nombre_completo.strip().split()
    
    if len(palabras) < 2:
        return "Nombre inválido"
    
    iniciales = [palabra[0].upper() for palabra in palabras]
    return ".".join(iniciales) + "."

# === TESTS ===
try:
    assert procesar_iniciales("Juan Perez Gomez") == "J.P.G.", "Error: el test 1 ha fallado."
    assert procesar_iniciales("maria silva") == "M.S.", "Error: considera casos límites en tu lógica."
    assert procesar_iniciales("Carlos") == "Nombre inválido", "Error: el caso base falló."
    assert procesar_iniciales("   ") == "Nombre inválido", "Error: los espacios vacíos deben ser inválidos."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")