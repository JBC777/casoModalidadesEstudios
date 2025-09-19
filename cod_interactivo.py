# -------------------------------------------
# Versión interactiva
# -------------------------------------------
# Aquí el usuario ingresa las modalidades, con su tiempo y dinero,
# y luego el algoritmo calcula cuál es la mejor.
# Se usa la misma lógica de A* (porque es más eficiente).
# -------------------------------------------

import heapq

def heuristica(datos):
    # Heurística = tiempo + dinero normalizado
    return datos["tiempo"] + (datos["dinero"] / 1_000_000)

def mejor_modalidad(modalidades):
    frontera = []
    for modalidad, datos in modalidades.items():
        costo = heuristica(datos)
        heapq.heappush(frontera, (costo, modalidad))
    
    mejor = heapq.heappop(frontera)
    return mejor[1], modalidades[mejor[1]]

if __name__ == "__main__":
    modalidades = {}

    print("=== Ingreso de modalidades ===")
    n = int(input("¿Cuántas modalidades deseas comparar?: "))

    for i in range(n):
        nombre = input(f"\nNombre de la modalidad #{i+1}: ")
        tiempo = int(input("Tiempo total en meses: "))
        dinero = int(input("Dinero total en COP: "))
        modalidades[nombre] = {"tiempo": tiempo, "dinero": dinero}
    
    # Ejecutamos la búsqueda
    mejor, datos = mejor_modalidad(modalidades)

    print("\n>>> Resultados con datos ingresados:")
    print("Mejor modalidad:", mejor)
    print("Tiempo total:", datos["tiempo"], "meses")
    print("Dinero total:", datos["dinero"], "COP")
