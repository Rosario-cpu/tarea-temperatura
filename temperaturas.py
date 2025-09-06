# Datos  importantes

import random


ciudades = ["Quito", "Loja", "Cuenca"]
dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
num_semanas = 2

# Crear matriz 3D: temperaturas[ciudad][semana][día]
temperaturas = []

for ciudad in ciudades:
    semanas = []
    for _ in range(num_semanas):
        dias = [random.randint(10, 30) for _ in dias_semana]
        semanas.append(dias)
    temperaturas.append(semanas)

 # Mostrar promedios por ciudad y semana
for i, ciudad in enumerate(ciudades):
    print(f"\n Ciudad: {ciudad}")
    for semana in range(num_semanas):
        suma = sum(temperaturas[i][semana])
        promedio = suma / len(dias_semana)
        print(f"  Semana {semana + 1}: Promedio = {promedio:.2f}°C")
        