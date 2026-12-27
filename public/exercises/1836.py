# === METADATA ===
# title: Conteo de Votos y Ganador
# description: Escribe una función que reciba una lista de nombres de candidatos votados y devuelva un diccionario con la cantidad de votos obtenidos por cada uno. Además, asegúrate de que devuelva el nombre del candidato con más votos. Si hay un empate o la lista está vacía, debe manejarlo apropiadamente (devuelve una tupla con el diccionario de conteo y el ganador, o "Empate").
# difficulty: Intermedio
# expected_output: ({'Ana': 3, 'Carlos': 2, 'Bea': 1}, 'Ana')
# hint: Utiliza un diccionario para acumular frecuencias recorriendo la lista, y luego busca la clave con el valor máximo.

# === SOLUTION ===
def contar_votos(votos):
    if not votos:
        return {}, None
    
    conteo = {}
    for candidato in votos:
        conteo[candidato] = conteo.get(candidato, 0) + 1
        
    max_votos = max(conteo.values())
    ganadores = [candidato for candidato, v in conteo.items() if v == max_votos]
    
    if len(ganadores) > 1:
        ganador = "Empate"
    else:
        ganador = ganadores[0]
        
    return conteo, ganador

# === TESTS ===
try:
    assert contar_votos(["Ana", "Carlos", "Ana", "Bea", "Carlos", "Ana"]) == ({'Ana': 3, 'Carlos': 2, 'Bea': 1}, 'Ana'), "Error: el test 1 ha fallado."
    assert contar_votos([]) == ({}, None), "Error: considera casos límites en tu lógica."
    assert contar_votos(["Ana", "Carlos", "Ana", "Carlos"]) == ({'Ana': 2, 'Carlos': 2}, 'Empate'), "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")