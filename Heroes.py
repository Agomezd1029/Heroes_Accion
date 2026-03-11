heroes = [
    {"nombre": "Spider-Man", "universo": "Marvel", "poder": "Agilidad", "nivel": 85},
    {"nombre": "Iron Man", "universo": "Marvel", "poder": "Tecnologia", "nivel": 90},
    {"nombre": "Batman", "universo": "DC", "poder": "Inteligencia", "nivel": 88},
    {"nombre": "Superman", "universo": "DC", "poder": "Fuerza", "nivel": 98}
]

grupo = []
total_puntos = 0
marvel = 0
dc = 0

for heroe in heroes:
    respuesta = input(f"¿Quieres agregar a {heroe['nombre']} a tu grupo? (si/no): ")

    if respuesta == "si":
        grupo.append(heroe["nombre"])
        total_puntos += heroe["nivel"]

        if heroe["universo"] == "Marvel":
            marvel += 1
        elif heroe["universo"] == "DC":
            dc += 1

print("Tu grupo es:", grupo)
print("Puntos totales:", total_puntos)
print("Heroes de Marvel:", marvel)
print("Heroes de DC:", dc)
