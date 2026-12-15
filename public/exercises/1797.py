# === METADATA ===
# title: Verificador de Números Primos Gemelos
# description: Escribe una función que determine si un número entero positivo dado es un número primo y, además, compruebe si forma parte de una pareja de "primos gemelos" (es decir, si el número menos 2 o el número más 2 también es primo). La función debe retornar True si el número es primo y tiene al menos un primo gemelo, y False en caso contrario. Nota: El 1 no es primo.
# difficulty: Intermedio
# expected_output: True
# hint: Primero crea una función auxiliar (o lógica) para verificar si un número es primo. Luego, verifica si el número en sí es primo y si (n - 2) o (n + 2) también son primos.

# === SOLUTION ===
def es_primo_gemelo(n: int) -> bool:
    if n <= 1:
        return False
    
    def es_primo(num: int) -> bool:
        if num <= 1:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    if not es_primo(n):
        return False

    return es_primo(n - 2) or es_primo(n + 2)

# === TESTS ===
try:
    assert es_primo_gemelo(5) == True, "Error: el test 1 ha fallado."
    assert es_primo_gemelo(4) == False, "Error: considera casos límites en tu lógica."
    assert es_primo_gemelo(11) == True, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")