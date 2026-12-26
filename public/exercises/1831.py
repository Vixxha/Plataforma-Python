# === METADATA ===
# title: Validador de Contraseñas Seguras y Contador de Intentos
# description: Escribe una función que valide una contraseña basada en ciertas reglas (longitud mínima de 8 caracteres, al menos un dígito y al menos una letra mayúscula). La función debe recibir una lista de contraseñas, iterar sobre ellas y retornar una lista con los resultados booleanos de la validación para cada una.
# difficulty: Intermedio
# expected_output: [True, False, True]
# hint: Puedes iterar sobre la lista con un bucle 'for' o comprensión de listas, y usar métodos de strings como .isupper(), .isdigit() y len().

# === SOLUTION ===
def validar_contraseñas(contraseñas):
    resultados = []
    for pwd in contraseñas:
        if not isinstance(pwd, str):
            resultados.append(False)
            continue
            
        tiene_longitud = len(pwd) >= 8
        tiene_mayuscula = any(c.isupper() for c in pwd)
        tiene_digito = any(c.isdigit() for c in pwd)
        
        if tiene_longitud and tiene_mayuscula and tiene_digito:
            resultados.append(True)
        else:
            resultados.append(False)
            
    return resultados

# === TESTS ===
try:
    assert validar_contraseñas(["Password123", "weak", "ANOTHER1"]) == [True, False, True], "Error: el test 1 ha fallado."
    assert validar_contraseñas(["short1", "NoDigitsHere", "12345678"]) == [False, False, False], "Error: considera casos límites en tu lógica."
    assert validar_contraseñas(["ValidPass1", "A1b2C3d4"]) == [True, True], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")