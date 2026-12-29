# === METADATA ===
# title: Validador de Contraseñas y Clasificador de Intentos
# description: Escribe una función que reciba una lista de cadenas de texto (contraseñas propuestas) y devuelva cuántas de ellas cumplen con los criterios de seguridad: longitud mínima de 8 caracteres, al menos una letra mayúscula y al menos un dígito numérico. La iteración debe detenerse inmediatamente (rompiendo el ciclo) si encuentra una contraseña completamente inválida que contenga la palabra prohibida "password" (sin importar mayúsculas o minúsculas). En ese caso, debe retornar -1.
# difficulty: Intermedio
# expected_output: 3
# hint: Usa un bucle 'for' para recorrer cada contraseña, aplica condiciones para validar los requisitos y recuerda usar 'break' si encuentras la palabra prohibida.

# === SOLUTION ===
def validar_contraseñas(lista_contraseñas):
    validas = 0
    for pwd in lista_contraseñas:
        if "password" in pwd.lower():
            return -1
        
        tiene_longitud = len(pwd) >= 8
        tiene_mayuscula = any(c.isupper() for c in pwd)
        tiene_digito = any(c.isdigit() for c in pwd)
        
        if tiene_longitud and tiene_mayuscula and tiene_digito:
            validas += 1
            
    return validas

# === TESTS ===
try:
    assert validar_contraseñas(["Abc12345", "Short1", "Valid99_Pass"]) == 2, "Error: el test 1 ha fallado."
    assert validar_contraseñas(["MyPass123", "password123", "A1b2C3d4"]) == -1, "Error: considera casos límites en tu lógica."
    assert validar_contraseñas(["abc", "def", "ghi"]) == 0, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")