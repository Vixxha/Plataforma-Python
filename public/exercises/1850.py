# === METADATA ===
# title: Contador de Votos de Elección Escolar
# description: Escribe una función que reciba una lista de nombres de candidatos votados y devuelva un diccionario donde las claves sean los nombres de los candidatos y los valores sean el número total de votos que recibió cada uno.
# difficulty: Básico
# expected_output: {"Ana": 3, "Luis": 2, "Carlos": 1}
# hint: Puedes iterar sobre la lista y usar el método get() del diccionario para manejar candidatos que aparecen por primera vez.

# === SOLUTION ===
def contar_votos(votos):
    resultado = {}
    for candidato in votos:
        resultado[candidato] = resultado.get(candidato, 0) + 1
    return resultado

# === TESTS ===
try:
    assert contar_votos(["Ana", "Luis", "Ana", "Carlos", "Luis", "Ana"]) == {"Ana": 3, "Luis": 2, "Carlos": 1}, "Error: el test 1 ha fallado."
    assert contar_votos(["Maria", "Maria", "Maria"]) == {"Maria": 3}, "Error: considera casos límites en tu lógica."
    assert contar_votos([]) == {}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")