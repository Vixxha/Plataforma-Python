# === METADATA ===
# title: Validador de Contraseñas Seguras
# description: Escribe una función que evalúe una lista de contraseñas y devuelva una nueva lista conteniendo únicamente aquellas que cumplan con los siguientes criterios de seguridad: tener una longitud mínima de 8 caracteres, contener al menos un número y contener al menos una letra mayúscula. Utiliza iteración y lógica condicional.
# difficulty: Intermedio
# expected_output: ['Password123', 'Segura2024']
# hint: Puedes recorrer la lista con un bucle for y usar los métodos de string como .isupper() y .isdigit() junto con condicionales para validar cada regla.

# === SOLUTION ===
def filtrar_contraseñas_seguras(lista_contraseñas):
    seguras = []
    for pwd in lista_contraseñas:
        if len(pwd) >= 8:
            tiene_mayuscula = False
            tiene_numero = False
            for char in pwd:
                if char.isupper():
                    tiene_mayuscula = True
                if char.isdigit():
                    tiene_numero = True
            
            if tiene_mayuscula and tiene_numero:
                seguras.append(pwd)
    return seguras

# === TESTS ===
try:
    assert filtrar_contraseñas_seguras(["Password123", "debil", "12345", "Segura2024", "sinmayusculas1"]) == ["Password123", "Segura2024"], "Error: el test 1 ha fallado."
    assert filtrar_contraseñas_seguras(["abc", "DEF", "123", "aB1"]) == [], "Error: considera casos límites en tu lógica."
    assert filtrar_contraseñas_seguras(["Abcdefg1", "Short1"]) == ["Abcdefg1"], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")