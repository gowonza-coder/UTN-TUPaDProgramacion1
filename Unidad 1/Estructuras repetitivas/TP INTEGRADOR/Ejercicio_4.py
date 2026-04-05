# Ejercicio 4 — “Escape Room: La Bóveda”

# 1. Definimos las variables iniciales para el Escape Room
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""



# 2. Le pedimos nombre al agente

nombre = input("Ingrese su nombre: ")

# Validamos que sean solo letras y que tenga al menos 1 letra
while  not nombre.isalpha() or len(nombre) == 0:
    nombre = input("ERROR. Ingrese un nombre de usuario válido: ")

# 3. Creamos un menú repetitivo

# Creamos el estado de juego y opcion del usuario
opcion_usuario = None
estado = "Inicio"

forzar_cerradura = 1 # Hacemos un conteo de los intentos de forcejeo

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and estado != "bloqueo":
    
        
    # Abrimos el menú
    print("1) Forzar cerradura 2) Hackear Panel 3) Descansar ")
    opcion_usuario = input("Opción: ")
    
    
    if not opcion_usuario.isdigit() or not ( 1 <= int(opcion_usuario) <= 3): #Validamos que elija un numero
        print("Error: ingrese un número válido.")
        continue
    
    opcion_usuario = int(opcion_usuario)
    
    if opcion_usuario == 1: # OPCION 1 - FORZAR CERRADURA
        energia -= 20 # Gasta 20 de energia usar esta opcion
        tiempo -= 2 # Gasta 2 de tiempo usar esta opción
        if forzar_cerradura >= 3 :
            alarma = True
            print("La cerradura se trabó.")
            pass
        elif energia < 40:
            numero = input("Hay riesgo de alarma, elegí un numero del 1 al 3: ")
            if not numero.isdigit() or not (1 <= int(numero) <= 3): #Validamos que elija un numero
                print("Error: ingrese un número válido.")
                continue
    
            numero = int(numero)
            if numero == 3:
                alarma = True
                print("Se activó la alarma y la cerradura no fue abierta.")
            else:
                if alarma == False:
                    cerraduras_abiertas += 1
                    print("Abriste una cerradura.")
        elif alarma == False:
            cerraduras_abiertas += 1
            print("Abriste una cerradura.")
        forzar_cerradura += 1 # Hacemos un conteo
    
    elif opcion_usuario == 2: # OPCION 2 - HACKEAR PANEL
        energia -= 10
        tiempo -= 3
        
        for x in range(4):
            codigo_parcial += "X"
            print(codigo_parcial)
        
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas +=1
            print("Abriste una cerradura.")
            codigo_parcial = "" # Reiniciamos el codigo para no abrir dos cerraduras seguidas por error
            pass

        forzar_cerradura = 1 # Reseteamos el conteo de forcejeos
    elif opcion_usuario == 3: # OPCION 3 - DESCANSAR
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100
        if alarma == True:
            energia -= 15
        
        forzar_cerradura = 1 # Reseteamos el conteo de forcejeos
    
    # Mostramos las estadisticas al jugador
    if alarma == True:
        alarma_stat = "Activada"
    elif alarma == False:
        alarma_stat = "Desactivada"
    print(f"Energia: {energia} - Tiempo: {tiempo} - Cerraduras abiertas: {cerraduras_abiertas} - Alarma: {alarma_stat}")
    
        
    
    # Validamos las condiciones de juego
    if cerraduras_abiertas == 3:
        estado = "victoria"
    elif alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Se bloqueó el sistema")
        estado = "bloqueo"
    elif energia <= 0 or tiempo <=0:
        estado = "derrota"
    
    

    
# Una vez ya no se está en juego pasamos a calificar cual fue el resultado segun las variables
# Condiciones de juego
if estado == "victoria":
    print(f"VICTORIA")
if estado == "derrota":
    print(f"DERROTA")
if estado == "bloqueo":
    print(f"DERROTA (bloqueo)")