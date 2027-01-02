# === METADATA ===
# title: Validador de Contraseñas Seguras
# description: Escribe una función que evalúe si una lista de contraseñas cumple con criterios básicos de seguridad. Una contraseña es válida si: tiene al menos 8 caracteres de longitud, contiene al menos un dígito numérico y contiene al menos una letra mayúscula. La función debe retornar una lista con aquellas contraseñas que sean válidas.
# difficulty: Intermedio
# expected_output: ['Password123', 'Segura2024']
# hint: Puedes utilizar bucles para recorrer la lista y métodos de strings como .isupper() y .isdigit() combinados con un bucle o comprensión de listas.

# === SOLUTION ===
def filtrar_contraseñas_seguras(contraseñas):
    validas = []
    for pwd in contraseñas:
        if len(pwd) >= 8:
            tiene_mayuscula = any(c.isupper() for c in pwd)
            tiene_digito = any(c.isdigit() for c in pwd)
            if tiene_mayuscula and tiene_digito:
                validas.append(pwd)
    return validas

# === TESTS ===
try:
    assert filtrar_contraseñas_seguras(["abc", "Password123", "short1", "Segura2024", "todominuscula1"]) == ["Password123", "Segura2024"], "Error: el test 1 ha fallado."
    assert filtrar_contraseñas_seguras(["solo", "letras", "mayusculas"]) == [], "Error: considera casos límites en tu lógica."
    assert filtrar_contraseñas_seguras(["A1234567"]) == ["A1234567"], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")