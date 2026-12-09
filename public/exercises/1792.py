# === METADATA ===
# title: Analizador de Frecuencia de Palabras
# description: Escribe una función que tome una cadena de texto, cuente la frecuencia de aparición de cada palabra (ignorando mayúsculas y minúsculas, así como signos de puntuación básicos) y devuelva un diccionario con los resultados.
# difficulty: Intermedio
# expected_output: {"hola": 2, "mundo": 1, "python": 1}
# hint: Puedes usar el método .lower() para estandarizar las palabras, y reemplazar signos de puntuación como comas o puntos antes de usar .split().

# === SOLUTION ===
import string

def contar_frecuencia_palabras(texto):
    # Limpiar signos de puntuación básicos
    for signo in string.punctuation:
        texto = texto.replace(signo, "")
    
    palabras = texto.lower().split()
    frecuencias = {}
    
    for palabra in palabras:
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
        
    return frecuencias

# === TESTS ===
try:
    assert contar_frecuencia_palabras("Hola mundo, hola Python.") == {"hola": 2, "mundo": 1, "python": 1}, "Error: el test 1 ha fallado."
    assert contar_frecuencia_palabras("Test de prueba! Test, otra vez.") == {"test": 2, "de": 1, "prueba": 1, "otra": 1, "vez": 1}, "Error: considera casos límites en tu lógica."
    assert contar_frecuencia_palabras("") == {}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")