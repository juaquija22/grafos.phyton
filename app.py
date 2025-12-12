def calcular_grados(edges_string):
    grado_entrada = {}
    grado_salida = {}
    pares = edges_string.split(';')
    
    for par in pares:
        if ':' in par:
            vertices = par.split(':')
            origen = vertices[0]
            destino = vertices[1]
            
            if origen not in grado_entrada:
                grado_entrada[origen] = 0
            if origen not in grado_salida:
                grado_salida[origen] = 0
                
            if destino not in grado_entrada:
                grado_entrada[destino] = 0
            if destino not in grado_salida:
                grado_salida[destino] = 0
            
            grado_salida[origen] += 1
            grado_entrada[destino] += 1
    
    vertices = set(list(grado_entrada.keys()) + list(grado_salida.keys()))
    grados_totales = {}
    
    for vertice in vertices:
        grado_total = grado_entrada.get(vertice, 0) + grado_salida.get(vertice, 0)
        grados_totales[vertice] = grado_total
    
    return grados_totales


def main():
    num_casos = int(input("Cuantos casos de prueba va a ingresar?: "))
    
    for i in range(num_casos):
        edges_input = input()

        grados = calcular_grados(edges_input)
        
        vertices_ordenados = sorted(grados.keys())
        
        resultado = []
        for vertice in vertices_ordenados:
            resultado.append(f"{vertice}={grados[vertice]}")
        
        print(", ".join(resultado))


if __name__ == "__main__":
    main()