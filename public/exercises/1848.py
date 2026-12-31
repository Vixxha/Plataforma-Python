# === METADATA ===
# title: Validador de Contraseña Segura
# description: Escribe una función que evalúe si una contraseña cumple con las siguientes reglas de seguridad: longitud mínima de 8 caracteres, debe contener al menos un dígito numérico y debe contener al menos una letra mayúscula. La función debe retornar True si cumple todas las condiciones y False en caso contrario.
# difficulty: Intermedio
# expected_output: True para "Python2023", False para "python"
# hint: Utiliza bucles o recorridos de cadenas junto con métodos como .isupper() y .isdigit() combinados con lógica condicional.

# === SOLUTION ===
def validar_contrasena(password):
    if not isinstance(password, str) or len(password) < 8:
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
    assert validar_contrasena("Python2023") == True, "Error: el test 1 ha fallado."
    assert validar_contrasena("python") == False, "Error: considera casos límites en tu lógica."
    assert validar_contrasena("PYTHON123") == False, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")