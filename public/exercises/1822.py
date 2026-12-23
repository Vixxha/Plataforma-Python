# === METADATA ===
# title: Validador de Contraseñas Seguras
# description: Escribe una función que evalúe si una contraseña cumple con requisitos mínimos de seguridad: al menos 8 caracteres de longitud, contener al menos un dígito numérico y contener al menos una letra mayúscula. La función debe retornar True si cumple con todo, y False en caso contrario.
# difficulty: Intermedio
# expected_output: True para "Python123", False para "debil"
# hint: Utiliza bucles o métodos de cadenas de texto (como .isupper() y .isdigit()) combinados con condicionales.

# === SOLUTION ===
def validar_contrasena(password):
    if len(password) < 8:
        return False
    
    tiene_mayuscula = False
    tiene_digito = False
    
    for caracter in password:
        if caracter.isupper():
            tiene_mayuscula = True
        if caracter.isdigit():
            tiene_digito = True
            
    return tiene_mayuscula and tiene_digito

# === TESTS ===
try:
    assert validar_contrasena("Python123") == True, "Error: el test 1 ha fallado."
    assert validar_contrasena("python") == False, "Error: considera casos límites en tu lógica."
    assert validar_contrasena("P1") == False, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")