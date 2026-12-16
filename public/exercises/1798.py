# === METADATA ===
# title: Verificador de Números Primos
# description: Escribe una función que determine si un número entero positivo es un número primo. Un número primo es aquel que solo es divisible por 1 y por sí mismo. Si el número es primo, debe retornar True, de lo contrario False.
# difficulty: Intermedio
# expected_output: True para 11, False para 4
# hint: Puedes verificar la divisibilidad iterando desde 2 hasta la raíz cuadrada del número. Recuerda que los números menores o iguales a 1 no son primos.

# === SOLUTION ===
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# === TESTS ===
try:
    assert es_primo(11) == True, "Error: el test 1 ha fallado."
    assert es_primo(4) == False, "Error: considera casos límites en tu lógica."
    assert es_primo(1) == False, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")