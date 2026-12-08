# === METADATA ===
# title: Analizador de Frecuencia de Palabras
# description: Escribe una función que tome una cadena de texto, la limpie de signos de puntuación básicos y cuente la frecuencia de cada palabra utilizando un diccionario. La función debe retornar un diccionario con las palabras en minúsculas como claves y su respectiva cantidad de apariciones como valores.
# difficulty: Intermedio
# expected_output: {'hola': 2, 'mundo': 1, 'cruel': 1}
# hint: Puedes usar .lower() para estandarizar las palabras, reemplazar signos comunes o usar .split() para separar el texto, y luego actualizar los valores en un diccionario.

# === SOLUTION ===
def contar_frecuencia_palabras(texto):
    import string
    # Eliminar puntuación
    for char in string.punctuation:
        texto = texto.replace(char, "")
    
    palabras = texto.lower().split()
    frecuencia = {}
    
    for palabra in palabras:
        frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
        
    return frecuencia

# === TESTS ===
try:
    assert contar_frecuencia_palabras("Hola mundo, hola cruel.") == {"hola": 2, "mundo": 1, "cruel": 1}, "Error: el test 1 ha fallado."
    assert contar_frecuencia_palabras("Python python PYTHON") == {"python": 3}, "Error: considera casos límites en tu lógica."
    assert contar_frecuencia_palabras("") == {}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")