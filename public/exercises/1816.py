# === METADATA ===
# title: Conteo de Votos y Ganador
# description: Escribe una función que reciba una lista de nombres de candidatos votados y devuelva un diccionario con la frecuencia de cada voto, además del nombre del candidato ganador. Si hay empate, devuelve el primer candidato alfabéticamente que haya alcanzado la máxima puntuación. La función debe retornar un diccionario con el formato `{"conteo": {candidato: votos}, "ganador": nombre}`. Si la lista está vacía, debe retornar un diccionario vacío `{}`.
# difficulty: Intermedio
# expected_output: {"conteo": {"Ana": 2, "Luis": 1}, "ganador": "Ana"}
# hint: Utiliza un diccionario para contar las frecuencias iterando sobre la lista. Luego, busca la clave con el valor máximo considerando el desempate alfabético.

# === SOLUTION ===
def procesar_votacion(votos):
    if not votos:
        return {}
    
    conteo = {}
    for candidato in votos:
        conteo[candidato] = conteo.get(candidato, 0) + 1
        
    max_votos = max(conteo.values())
    candidatos_max = [c for c, v in conteo.items() if v == max_votos]
    ganador = sorted(candidatos_max)[0]
    
    return {
        "conteo": conteo,
        "ganador": ganador
    }

# === TESTS ===
try:
    assert procesar_votacion(["Ana", "Luis", "Ana"]) == {"conteo": {"Ana": 2, "Luis": 1}, "ganador": "Ana"}, "Error: el test 1 ha fallado."
    assert procesar_votacion([]) == {}, "Error: considera casos límites en tu lógica."
    assert procesar_votacion(["Carlos", "Bea", "Carlos", "Bea"]) == {"conteo": {"Carlos": 2, "Bea": 2}, "ganador": "Bea"}, "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")