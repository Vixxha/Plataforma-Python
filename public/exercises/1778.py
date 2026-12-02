# === METADATA ===
# title: Validador de Contraseñas Seguras
# description: Escribe una función que evalúe una lista de contraseñas y devuelva una nueva lista conteniendo únicamente aquellas que cumplan con los siguientes criterios: longitud mínima de 8 caracteres, al menos un dígito numérico, y al menos una letra mayúscula. Utiliza iteración y lógica condicional.
# difficulty: Intermedio
# expected_output: ['Password123', 'SecurePass1']
# hint: Puedes iterar sobre cada contraseña de la lista y usar métodos de strings como isupper(), isdigit(), o len() combinados con un bucle for y condicionales if.

# === SOLUTION ===
def filtrar_contraseñas_seguras(lista_contraseñas):
    seguras = []
    for passw in lista_contraseñas:
        if len(passw) >= 8:
            tiene_digito = False
            tiene_mayuscula = False
            for char in passw:
                if char.isdigit():
                    tiene_digito = True
                if char.isupper():
                    tiene_mayuscula = True
            if tiene_digito and tiene_mayuscula:
                seguras.append(passw)
    return seguras

# === TESTS ===
try:
    assert filtrar_contraseñas_seguras(["corto1", "Password123", "todominusc", "12345678", "SecurePass1"]) == ["Password123", "SecurePass1"], "Error: el test 1 ha fallado."
    assert filtrar_contraseñas_seguras(["abc", "DEF", "123"]) == [], "Error: considera casos límites en tu lógica."
    assert filtrar_contraseñas_seguras(["Abcdefg1"]) == ["Abcdefg1"], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")