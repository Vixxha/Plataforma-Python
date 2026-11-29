# === METADATA ===
# title: Conteo de Votos y Ganador
# description: Escribe una función que reciba una lista de nombres de candidatos votados en una elección y devuelva un diccionario con la cantidad de votos que obtuvo cada uno. Además, si hay votos, debe identificar y retornar también al ganador (en caso de empate, el primero que alcance el máximo de votos). Implementa esto retornando una tupla con el diccionario de conteo y el nombre del ganador.
# difficulty: Intermedio
# expected_output: ({'Ana': 3, 'Carlos': 2, 'Bea': 1}, 'Ana')
# hint: Usa un diccionario para ir acumulando las frecuencias de cada candidato iterando sobre la lista. Luego, busca la clave con el valor máximo.

# === SOLUTION ===
def contar_votos(votos):
    if not votos:
        return {}, None
    
    conteo = {}
    for candidato in votos:
        conteo[candidato] = conteo.get(candidato, 0) + 1
        
    ganador = max(conteo, key=conteo.get)
    return conteo, ganador

# === TESTS ===
try:
    assert contar_votos(["Ana", "Carlos", "Ana", "Bea", "Carlos", "Ana"]) == ({'Ana': 3, 'Carlos': 2, 'Bea': 1}, 'Ana'), "Error: el test 1 ha fallado."
    assert contar_votos(["Luis", "Luis", "Maria", "Maria", "Luis"]) == ({'Luis': 3, 'Maria': 2}, 'Luis'), "Error: considera casos límites en tu lógica."
    assert contar_votos([]) == ({}, None), "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")