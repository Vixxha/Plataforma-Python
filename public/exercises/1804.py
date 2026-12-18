# === METADATA ===
# title: Conteo de Votos y Ganador
# description: Escribe una función que reciba una lista de nombres de candidatos votados y devuelva un diccionario con la cantidad de votos obtenidos por cada uno, además de identificar al ganador. Si hay un empate en el primer lugar, debe retornar una lista con los nombres de los ganadores, o un solo string si hay un único ganador.
# difficulty: Intermedio
# expected_output: {'Ana': 3, 'Carlos': 2, 'Beatriz': 3} -> ['Ana', 'Beatriz']
# hint: Utiliza un diccionario para contar las frecuencias de cada candidato y luego busca el valor máximo para determinar quién o quiénes tienen la mayor cantidad de votos.

# === SOLUTION ===
def contar_votos(votos):
    if not votos:
        return []
    
    conteo = {}
    for candidato in votos:
        conteo[candidato] = conteo.get(candidato, 0) + 1
        
    max_votos = max(conteo.values())
    ganadores = [candidato for candidato, count in conteo.items() if count == max_votos]
    
    if len(ganadores) == 1:
        return ganadores[0]
    return sorted(ganadores)

# === TESTS ===
try:
    assert contar_votos(["Ana", "Carlos", "Ana", "Beatriz", "Carlos", "Ana"]) == "Ana", "Error: el test 1 ha fallado."
    assert contar_votos(["Ana", "Carlos", "Ana", "Carlos"]) == ["Ana", "Carlos"], "Error: considera casos límites en tu lógica."
    assert contar_votos([]) == [], "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")