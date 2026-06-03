import os
import random

columnas = 45  
filas = 26

# Esta matriz guardará las celulas vivas y muertas
tablero = [[0 for _ in range(columnas)] for _ in range(filas)]

def imprimir_tablero():
    print("      === JUEGO DE LA VIDA ===\n")
    
    print("  ", end="") 
    for col in range(columnas):
        # {:4} = espacios de ancho
        print(f"{col:4}", end="")
    print() 
    
    # 65 es A en ASCII y asi sucesivamente
    codigo_letra = 65 
    
    for f in range(filas):
        #Aqui pasamos de numero a letra
        letra_fila = chr(codigo_letra)
        
        # Imprimimos la letra de la fila ocupando 2 espacios, y luego los datos
        print(f"{letra_fila:2}", end="")
        
        for c in range(columnas):
            # LÓGICA CORREGIDA: Ahora leemos el valor real de la matriz
            if tablero[f][c] == 1:
                print(" [O]", end="")  # Si está viva, dibujamos la O
            else:
                print(" [ ]", end="")  # Si está muerta, el cuadro vacío
            
        print() 
        
        # Se le suma 1 a la letra en ASCII
        codigo_letra += 1
        if codigo_letra > 90:
            codigo_letra = 65

#if celula == 1 then vivo, else celula == 0 then muerta
def poblar_tablero():
    for f in range(filas):
        for c in range(columnas):
            celula = random.randint(0,1)
            if celula == 1:
                tablero[f][c] = 1
            else:
                tablero[f][c] = 0

poblar_tablero()   # Primero llenamos la matriz con datos aleatorios de 0 y 1
imprimir_tablero() # Después dibujamos el tablero leyendo esos datos