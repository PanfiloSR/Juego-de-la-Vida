import os
import random
import sys
import time

columnas = 30 #45 
filas = 26    #26

# Esta matriz guardará las celulas vivas y muertas
tablero = [[0 for _ in range(columnas)] for _ in range(filas)]

def imprimir_tablero():
    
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


def celulas_vecinas():

    global tablero #Se cambiara la variable original del tablero

    tablero_copia = [[0 for _ in range(columnas)] for _ in range(filas)] #Se crea una copia del mismo tamaño

    for f in range(filas):
        for c in range(columnas):
            
            #Para cada celula se hacen listas en X y Y para coordenadas vecinas
            celula_vecinaX = []
            celula_vecinaY = []
            celulas_vivas = 0 
            
            # Aquí se hace una mini matriz alrededor de la celula viva o muerta
            for vf in range(f - 1, f + 2): #Esto significa que va desde la fila anterior hasta una mayor
                for vc in range(c - 1, c + 2): #Esto significa que va desde la columna anterior hasta una mayor
                    
                    #  Para no salirnos de la matriz 
                    if 0 <= vf < filas and 0 <= vc < columnas:
                        
                        # Si es la posicion de la celula actual, no se hace nada
                        if vf == f and vc == c:
                            continue
                        
                        # Una vez se encuentra a vecina, se checa si esta viva
                        if tablero[vf][vc] == 1:
                            celula_vecinaX.append(vf) # .append() guarda el valor al final de la lista
                            celula_vecinaY.append(vc)
                            celulas_vivas += 1
                            
            # La copia es la que se modificara con las reglas, para no afectar durante el ciclo
            tablero_copia[f][c] = transformar_celulas(celulas_vivas, tablero[f][c])
            """
            if tablero[f][c] == 1:
                print(f"Célula en ({f},{c}) tiene {celulas_vivas} vecinos vivos.")
            """
            

    tablero = tablero_copia

def transformar_celulas(celulas_vivas, estado_celula):
    match (celulas_vivas, estado_celula):
        
        case (2, 1) | (3, 1): # Celula viva y 2 o 3 vecinos vivos, queda viva
            return 1

        case (3, 0): # Tres vecinas vivas y la celula muerta, revive
            # la celula pasa de 0 a 1 pero no ahorita, se hace al final del ciclo para no afectar el conteo de vecinos
            return 1

        case (vecinos, 1) if vecinos > 3: # Más de tres vecinas vivas y la celula viva, muere por sobrepoblación
            # la celula pasa de 1 a 0 pero no ahorita, se hace al final del ciclo para no afectar el conteo de vecinos
            return 0

        case (vecinos, 1) if vecinos < 2: # Menos de dos vecinas vivas y la celula viva, muere por soledad
            return 0

        case _: # Cualquier otra cosa
            return estado_celula


def volver_al_menu():
    while True:
        opcion = input("\nPresiona 1 para volver al menú: ")
        if opcion == "1":
            break

def main():
    while True:
        
        print("=== MENÚ PRINCIPAL ===")
        print("1) Para ver las generaciones")
        print("2) Para solo ver un tablero actualizandose")
        print("3) Salir")

        try:
            opcion = int(input("Selecciona una opción: "))
        except ValueError:
            print("\nPor favor, introduce un número válido.")
            continue

        os.system('cls' if os.name == 'nt' else 'clear')

        match opcion:
            case 1:
                print("      === JUEGO DE LA VIDA ===\n")

                poblar_tablero() # Primero llenamos la matriz con datos aleatorios de 0 y 1
                
                for generacion in range(20):
                    print(f"--- GENERACIÓN {generacion + 1} ---")
                    imprimir_tablero()  # Después dibujamos el tablero leyendo esos datos
                    celulas_vecinas()   #Contamos vecinos y aplicamos las reglas para cada célula viva
                    time.sleep(0.3)

                volver_al_menu() # Pausa
                os.system('cls' if os.name == 'nt' else 'clear')
            case 2:
                poblar_tablero()

                for generacion in range(20):
                    # Limpiamos la pantalla para que el tablero se dibuje siempre en el mismo lugar
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print(f"--- GENERACIÓN {generacion + 1} ---")
                    imprimir_tablero()  # Dibujamos el tablero en su estado actual
                    celulas_vecinas()   # Contamos vecinos y aplicamos las reglas (actualiza al siguiente turno)
                    time.sleep(1.0)

                volver_al_menu() # Pausa
                os.system('cls' if os.name == 'nt' else 'clear')
            case 3:
                print("Saliendo...")
                sys.exit()
            case _:
                print("Opción no válida.")
    
        

# Para arrancar el programa completo
if __name__ == "__main__":
    main()