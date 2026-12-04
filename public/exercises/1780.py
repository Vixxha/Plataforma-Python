# === METADATA ===
# title: Analizador de Frecuencia de Palabras
# description: Escribe una función que tome una cadena de texto, la limpie de puntuación básica y devuelva un diccionario con la frecuencia de cada palabra (convertidas a minúsculas para evitar duplicados por mayúsculas).
# difficulty: Intermedio
# expected_output: {"hola": 2, "mundo": 1}
# hint: Puedes usar .lower(), .split() y el método .get() de los diccionarios para contar eficientemente.

# === SOLUTION ===
def contar_frecuencia_palabras(texto):
    # Eliminar signos de puntuación comunes y convertir a minúsculas
    for caracter in ".,;:!?¡¿":
        texto = texto.replace(caracter, "")
    
    palabras = texto.lower().split()
    frecuencias = {}
    
    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
        
    return frecuencias

# === TESTS ===
try:
    assert contar_frecuencia_palabras("Hola mundo hola") == {"hola": 2, "mundo": 1}, "Error: el test 1 ha fallado."
    assert contar_frecuencia_palabras("Python es genial. Python mola, sí.") == {"python": 2, "es": 1, "genial": 1, "mola": 1, "sí": 1}, "Error: considera casos límites en tu lógica."
    assert contar_frecuencia_palabras("") == {}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")