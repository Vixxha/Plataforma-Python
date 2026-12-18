# === METADATA ===
# title: Conteo y Búsqueda de Frecuencias de Palabras
# description: Escribe una función que tome una cadena de texto, cuente la frecuencia de cada palabra (ignorando mayúsculas/minúsculas y puntuación básica) utilizando un diccionario, y devuelva la palabra que más se repite. En caso de empate, devuelve cualquiera de ellas.
# difficulty: Intermedio
# expected_output: "python"
# hint: Usa el método .lower() y .split() para procesar el texto, y un diccionario para almacenar las frecuencias. Luego, busca la clave con el valor máximo.

# === SOLUTION ===
def palabra_mas_frecuente(texto):
    # Limpiar el texto de puntuación básica y convertir a minúsculas
    limpio = "".join(c if c.isalnum() or c.isspace() else " " for c in texto)
    palabras = limpio.lower().split()
    
    if not palabras:
        return ""
    
    frecuencias = {}
    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
        
    # Encontrar la palabra con la frecuencia máxima
    palabra_max = max(frecuencias, key=frecuencias.get)
    return palabra_max

# === TESTS ===
try:
    assert palabra_mas_frecuente("Python es genial y Python es divertido") == "python", "Error: el test 1 ha fallado."
    assert palabra_mas_frecuente("Manzana pera manzana plátano manzana pera") == "manzana", "Error: considera casos límites en tu lógica."
    assert palabra_mas_frecuente("Hola mundo") == "hola", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")