# === METADATA ===
# title: Verificador de Números Primos y Divisores
# description: Escribe una función que reciba un número entero positivo y devuelva un diccionario con dos claves: 'es_primo' (un booleano que indica si el número es primo o no) y 'divisores' (una lista ordenada de todos sus divisores).
# difficulty: Intermedio
# expected_output: {'es_primo': True, 'divisores': [1, 7]}
# hint: Puedes iterar desde 1 hasta el número dado para encontrar los divisores (números que dividen al input con resto 0). Un número primo es aquel que tiene exactamente dos divisores: 1 y él mismo.

# === SOLUTION ===
def analizar_numero(n):
    divisores = [i for i in range(1, n + 1) if n % i == 0]
    es_primo = len(divisores) == 2
    return {
        'es_primo': es_primo,
        'divisores': divisores
    }

# === TESTS ===
try:
    assert analizar_numero(7) == {'es_primo': True, 'divisores': [1, 7]}, "Error: el test 1 ha fallado."
    assert analizar_numero(4) == {'es_primo': False, 'divisores': [1, 2, 4]}, "Error: considera casos límites en tu lógica."
    assert analizar_numero(1) == {'es_primo': False, 'divisores': [1]}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")