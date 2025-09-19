# -------------------------------------------
# Búsqueda Informada (A*)
# -------------------------------------------
# En este código usamos una heurística para priorizar
# cuál modalidad parece mejor antes de explorar todas.
# La heurística es tiempo + dinero normalizado.
# Con esto, el algoritmo encuentra más rápido la mejor opción.
# -------------------------------------------

import heapq

# Diccionario con modalidades y sus valores
modalidades = {
    "Presencial": {"tiempo": 10 * 6, "dinero": 54546000},
    "Distancia": {"tiempo": 10 * 4, "dinero": 52200000},
    "Virtual": {"tiempo": 10 * 4, "dinero": 38800000}
}

# Heurística que combina tiempo y dinero
def heuristica(modalidad):
    datos = modalidades[modalidad]
    return datos["tiempo"] + (datos["dinero"] / 1_000_000)

def a_star():
    frontera = []  # Cola de prioridad (heap)
    
    # Insertamos todas las modalidades con su costo estimado
    for modalidad in modalidades:
        costo = heuristica(modalidad)
        heapq.heappush(frontera, (costo, modalidad))
    
    # Extraemos el de menor costo (el "mejor")
    mejor = heapq.heappop(frontera)
    return mejor[1], modalidades[mejor[1]]

if __name__ == "__main__":
    modalidad, datos = a_star()
    print(">>> Resultados con A* (informada):")
    print("Mejor modalidad:", modalidad)
    print("Tiempo total:", datos["tiempo"], "meses")
    print("Dinero total:", datos["dinero"], "COP")
