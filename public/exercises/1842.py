# === METADATA ===
# title: Validador de Contraseñas Seguras y Contador de Intentos
# description: Escribe una función que reciba una lista de contraseñas (cadenas de texto) y devuelva una lista con aquellas que son consideradas "seguras". Una contraseña es segura si cumple con las siguientes condiciones: tiene una longitud mínima de 8 caracteres, contiene al menos un dígito numérico y contiene al menos una letra mayúscula. La función debe iterar sobre la lista y aplicar esta lógica condicional.
# difficulty: Intermedio
# expected_output: ['Password123', 'Segura99']
# hint: Puedes usar los métodos de string como .isupper(), .any() o un bucle con condicionales y un bucle interno o iteración sobre los caracteres para verificar los requisitos.

# === SOLUTION ===
def filtrar_contraseñas_seguras(contraseñas):
    seguras = []
    for pwd in contraseñas:
        if len(pwd) >= 8:
            tiene_mayus = False
            tiene_digito = False
            for char in pwd:
                if char.isupper():
                    tiene_mayus = True
                if char.isdigit():
                    tiene_digito = True
            if tiene_mayus and tiene_digito:
                seguras.append(pwd)
    return seguras

# === TESTS ===
try:
    assert filtrar_contraseñas_seguras(["abc1", "Password123", "short", "SOLONUMEROS123", "SinNumeroABC"]) == ["Password123"], "Error: el test 1 ha fallado."
    assert filtrar_contraseñas_seguras(["Ab1", "Segura99", "todominusculas1", "OTRAMUYFRAGIL"]) == ["Segura99"], "Error: considera casos límites en tu lógica."
    assert filtrar_contraseñas_seguras(["abc", "def", "ghi"]) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")