# Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

# Paso 1: Configuración del Personaje 
nombre = input("Escriba el nombre del gladiador: ")

# Validamos que sean solo letras y que tenga al menos 1 letra
while  not nombre.isalpha() or len(nombre) == 0:
    nombre = input("Error: Solo se permiten letras")

# Paso 2: Inicialización de Estadísticas

vida_del_gladiador = int(100)
vida_del_enemigo = int(100)
pociones_vida = int(3)
daño_base_AP = int(15)
daño_base_enemigo = int(12)
turno_gladiador = True

# Paso 3: El Ciclo de Combate 
# Creamos un ciclo de combate, se repita mientras ambos combatientes tengan mas de 0 puntos de vida
print("=== INICIO DEL COMBATE ===")

while vida_del_gladiador > 0 and vida_del_enemigo > 0 :
    
    print(f"{nombre} (HP: {vida_del_gladiador}) vs Enemigo (HP: {vida_del_enemigo}) | Pociones: {pociones_vida}")
    
    # Abrimos el menú
    print("1. Ataque pesado 2. Ráfaga Veloz 3. Curar ")
    opcion_usuario = input("Opción: ")
    
    
    while not opcion_usuario.isdigit() or not ( 1 <= int(opcion_usuario) <= 3): #Validamos que elija un numero y que esté entre 1 y 3
        print("Error: ingrese un número válido.")
        opcion_usuario = input("Opción: ")
        
    
    opcion_usuario = int(opcion_usuario)
    
    if opcion_usuario == 1: # OPCION 1 - Ataque pesado
        if vida_del_enemigo < 20 :
            daño_final = daño_base_AP * 1.5
            vida_del_enemigo -= int(daño_final)
        elif vida_del_enemigo >= 20:
            vida_del_enemigo -= daño_base_AP
            daño_final = daño_base_AP
        print(f"¡Atacaste al enemigo por {daño_final} puntos de daño!")
        
    elif opcion_usuario == 2: # OPCION 2 - RÁFAGA VELOZ
        print(")>> ¡Inicias una ráfaga de golpes!")
        
        # Creamos un bucle para repetir el golpe 3 veces
        for x in range(3):
            vida_del_enemigo -= 5
            print (f"> Golpe conectado por 5 de daño.")
    
    elif opcion_usuario == 3: # OPCION 3 - CURAR
        # Si tiene pociones se cura 30 de vida
        if pociones_vida > 0:
            vida_del_gladiador += 30
            pociones_vida -= 1
            print("Te curaste 30 de vida.")
        else: # Si no tiene pierde el turno
            print("¡No quedan pociones!")
    
    # Mostramos el turno del enemigo
    vida_del_gladiador -= daño_base_enemigo
    
    # Si el gladiador usa la Ráfaga veloz el enemigo contraataca
    if opcion_usuario == 2:
        print(">> ¡El enemigo contraataca por 12 puntos!")
    else: # Si hace otra cosa se muestra su ataque normal
        print(f">¡El enemigo te atacó por {daño_base_enemigo} puntos de daño!")
    
# Una vez ya no se está en juego pasamos a calificar cual fue el resultado segun las variables
if vida_del_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
elif vida_del_gladiador <= 0:
    print("DERROTA. Has caído en combate.")