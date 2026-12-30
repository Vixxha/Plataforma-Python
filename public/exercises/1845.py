# === METADATA ===
# title: Formateador de Nombres de Usuario
# description: Escribe una función que tome el nombre completo de una persona, elimine los espacios sobrantes al inicio y al final, ponga en mayúscula la primera letra de cada nombre y apellido, y finalmente reemplace los espacios entre las palabras por un guion bajo (_).
# difficulty: Intermedio
# expected_output: "Ana_Maria_Gomez"
# hint: Puedes usar métodos de strings como strip(), title() y replace() o split().

# === SOLUTION ===
def formatear_nombre_usuario(nombre_completo):
    nombre_limpio = nombre_completo.strip()
    nombre_formateado = nombre_limpio.title()
    return nombre_formateado.replace(" ", "_")

# === TESTS ===
try:
    assert formatear_nombre_usuario("  ana maria gomez  ") == "Ana_Maria_Gomez", "Error: el test 1 ha fallado."
    assert formatear_nombre_usuario("juan PEREZ") == "Juan_Perez", "Error: considera casos límites en tu lógica."
    assert formatear_nombre_usuario("  MARIA DEL CARMEN  ") == "Maria_Del_Carmen", "Error: el caso base falló."
except NameError:
    raise AssertionError("La función solicitada no está definida. Verifica el nombre.")