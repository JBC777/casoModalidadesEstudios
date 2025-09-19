# -------------------------------------------
# Búsqueda No Informada (BFS)
# -------------------------------------------
# En este código recorremos todas las modalidades "a ciegas"
# y al final nos quedamos con la que tiene menor costo total.
# El costo se calcula como: tiempo + dinero normalizado (dinero/1,000,000)
# para que ambos valores sean comparables.
# -------------------------------------------

from collections import deque

# Diccionario con modalidades y sus valores
modalidades = {
    "Presencial": {"tiempo": 10 * 6, "dinero": 54546000},   # 10 semestres de 6 meses
    "Distancia": {"tiempo": 10 * 4, "dinero": 52200000},    # 10 cuatrimestres de 4 meses
    "Virtual": {"tiempo": 10 * 4, "dinero": 38800000}       # 10 semestres virtuales
}

def bfs():
    # Cola para recorrer todas las modalidades (simulación de BFS)
    cola = deque(modalidades.keys())
    
    mejor = None  # Aquí guardaremos la mejor modalidad encontrada
    
    for modalidad in cola:
        datos = modalidades[modalidad]
        # Costo total = tiempo + dinero normalizado
        costo = datos["tiempo"] + datos["dinero"] / 1_000_000
        
        # Si no hay mejor aún, o encontramos una más barata, la guardamos
        if mejor is None or costo < mejor[1]:
            mejor = (modalidad, costo, datos)
    
    return mejor

if __name__ == "__main__":
    modalidad, costo, datos = bfs()
    print(">>> Resultados con BFS (no informada):")
    print("Mejor modalidad:", modalidad)
    print("Tiempo total:", datos["tiempo"], "meses")
    print("Dinero total:", datos["dinero"], "COP")

