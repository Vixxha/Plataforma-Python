# === METADATA ===
# title: Analizador de Acrónimos
# description: Escribe una función que tome una cadena de texto (una frase) y devuelva su acrónimo en mayúsculas. El acrónimo se forma tomando la primera letra de cada palabra, ignorando palabras de enlace comunes (como "de", "el", "la", "en", "y") a menos que sean la única palabra.
# difficulty: Intermedio
# expected_output: "O.T.A.N." (para "Organización del Tratado del Atlántico Norte")
# hint: Usa el método .split() para separar las palabras, filtra las palabras comunes y usa .upper() y .join() para construir el resultado.

# === SOLUTION ===
def generar_acronimo(frase):
    palabras_ignorar = {"de", "del", "el", "la", "los", "las", "en", "y", "a", "un", "una"}
    palabras = frase.split()
    
    if not palabras:
        return ""
        
    iniciales = []
    for i, palabra in enumerate(palabras):
        palabra_limpia = ''.join(c for c in palabra if c.isalnum())
        if not palabra_limpia:
            continue
        # Si no es una palabra a ignorar o es la primera palabra, tomamos su inicial
        if palabra_limpia.lower() not in palabras_ignorar or i == 0:
            iniciales.append(palabra_limpia[0].upper())
            
    return "".join(iniciales)

# === TESTS ===
try:
    assert generar_acronimo("Organización del Tratado del Atlántico Norte") == "OTAN", "Error: el test 1 ha fallado."
    assert generar_acronimo("sistema de posicionamiento global") == "SPG", "Error: considera casos límites en tu lógica."
    assert generar_acronimo("hola mundo") == "HM", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")