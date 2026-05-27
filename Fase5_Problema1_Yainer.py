# Fase 5 – Evaluación Final POA
# Problema 1 - Clasificación de sesiones de clientes

sesiones = [
    [101, 200, 10],
    [102, 50, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 80, 1]
]

def clasificar_sesion(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("ID Cliente | Clasificación")
print("--------------------------")

for sesion in sesiones:
    resultado = clasificar_sesion(sesion[1], sesion[2])
    print(f"{sesion[0]} | {resultado}")
