# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

# Condiciones : Lunes : 4 turnos / Martes : 3 turnos

# CREAMOS LOS TURNOS PARA GUARDARLOS MAS ADELANTE

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

#1. Le pedimos nombre al operador

nombre = input("Ingrese su nombre: ")

# Validamos que sean solo letras y que tenga al menos 1 letra
while  not nombre.isalpha() or len(nombre) == 0:
    nombre = input("ERROR. Ingrese un nombre de usuario válido: ")
    
#2. Mostramos el menú al operador


opcion_usuario = 0
while opcion_usuario != 5:
    print("1) Reservar turno 2) Cancelar turno 3) Ver agenda del día 4) Ver resumen general 5) Cerrar sistema")
    opcion_usuario = input("Opción: ")
    
    
    if not opcion_usuario.isdigit(): 
        print("Error: ingrese un número válido.")
        continue
    
    opcion_usuario = int(opcion_usuario)
    
    
    if not (1 <= opcion_usuario <= 5): 
        print("Error: opción fuera de rango.")
    else:
        if opcion_usuario == 1: # OPCION 1 DEL MENU - AGENDAR TURNO
            opcion_submenu = input("1. Lunes, 2. Martes: ")
            while not opcion_submenu.isdigit() or not (1 <= int(opcion_submenu) <= 2): 
                print("Error: ingrese un número válido.")
                opcion_submenu = input("1. Lunes, 2. Martes: ")
            opcion_submenu = int(opcion_submenu)
            
            # Pedimos nombre al paciente
            paciente = input("Ingrese el nombre del paciente: ")
            while not paciente.isalpha() or len(paciente) == 0: 
                print("Error: ingrese un nombre válido.")
                paciente = input("Ingrese el nombre del paciente: ")
            
            # Verificamos que no esté repitiendo un turno en ese dia y guardamos en el primer espacio libre
            if opcion_submenu == 1:
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    # TURNO REPETIDO
                    print("Ya tienes un turno para este dia.")
                    continue
                else:   
                    if lunes1 == "":
                        lunes1 = paciente
                    elif lunes2 == "":
                        lunes2 = paciente
                    elif lunes3 == "":
                        lunes3 = paciente
                    elif lunes4 == "":
                        lunes4 = paciente
                    else:
                        print("No hay turnos disponibles")
            elif opcion_submenu == 2:
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    # TURNO REPETIDO
                    print("Ya tienes un turno para este dia.")
                    continue
                else:   
                    if martes1 == "":
                        martes1 = paciente
                    elif martes2 == "":
                        martes2 = paciente
                    elif martes3 == "":
                        martes3 = paciente
                    else:
                        print("No hay turnos disponibles")
        elif opcion_usuario == 2: # OPCION 2 DEL MENU - CANCELAR TURNO
            cancelar_turno = input("1. Lunes, 2. Martes: ")
            while not cancelar_turno.isdigit() or not (1 <= int(cancelar_turno) <= 2): 
                print("Error: ingrese un número válido.")
                cancelar_turno = input("1. Lunes, 2. Martes: ")
            cancelar_turno = int(cancelar_turno)
            # Pedimos nombre al paciente
            paciente = input("Ingrese el nombre del paciente: ")
            while not paciente.isalpha() or len(paciente) == 0: 
                print("Error: ingrese un nombre válido.")
                paciente = input("Ingrese el nombre del paciente: ")
                    
            if cancelar_turno == 1:
                
                if lunes1 == paciente:
                    lunes1 = ""
                    print(f"Turno de {paciente} cancelado")
                elif lunes2 == paciente:
                    lunes2 = ""
                    print(f"Turno de {paciente} cancelado")
                elif lunes3 == paciente:
                    lunes3 = ""
                    print(f"Turno de {paciente} cancelado")
                elif lunes4 == paciente:
                    lunes4 = ""
                    print(f"Turno de {paciente} cancelado")
                else:
                    print("El paciente no tiene turno en este día.")
            elif cancelar_turno == 2:
                if martes1 == paciente: #Guardamos en el primer espacio que haya libre 
                    martes1 = ""
                    print(f"Turno de {paciente} cancelado")
                elif martes2 == paciente:
                    martes2 = ""
                    print(f"Turno de {paciente} cancelado")
                elif martes3 == paciente:
                    martes3 = ""
                    print(f"Turno de {paciente} cancelado")
                else:
                    print("No tienes ningun turno este dia.")
                    
        elif opcion_usuario == 3: # OPCION 2 DEL MENU - VER AGENDA DEL DIA
            opcion_submenu = input("1. Lunes, 2. Martes: ")
            while not opcion_submenu.isdigit() or not (1 <= int(opcion_submenu) <= 2): 
                print("Error: ingrese un número válido.")
                opcion_submenu = input("1. Lunes, 2. Martes: ")
            opcion_submenu = int(opcion_submenu)
            if opcion_submenu == 1:
                contador = 1
                for d in lunes1,lunes2,lunes3,lunes4:
                    if d == "":
                        print(f"Turno {contador}. Libre")
                    else:
                        print(f"Turno {contador}. {d}")
                    contador += 1
            elif opcion_submenu == 2:
                contador = 1
                for d in martes1,martes2,martes3:
                    if d == "":
                        print(f"Turno {contador}. (libre)")
                    else:
                        print(f"Turno {contador}. {d}")
                    contador += 1
        elif opcion_usuario == 4: # OPCION 3 DEL MENU - VER RESUMEN GENERAL
            # Resumen Lunes
            ocupados_lunes = 0
            libres_lunes = 0
            for n in lunes1,lunes2,lunes3,lunes4:
                if n == "":
                    libres_lunes += 1
                else:
                    ocupados_lunes += 1
            # Resumen Martes
            ocupados_martes = 0
            libres_martes = 0
            for n in martes1,martes2,martes3:
                if n == "":
                    libres_martes += 1
                else:
                    ocupados_martes += 1
            
            # Definimos el dia con más turnos ocupados
            if ocupados_lunes > ocupados_martes:
                mas_ocupado = "Lunes"
            elif ocupados_martes > ocupados_lunes:
                mas_ocupado = "Martes"
            else:
                mas_ocupado = "Empate"
            
            # Mostramos el resumen
            print(f"Lunes: {ocupados_lunes} ocupados, {libres_lunes} libres.")
            print(f"Martes: {ocupados_martes} ocupados, {libres_martes} libres.")
            print(f"Dia con más turnos: {mas_ocupado}")
        elif opcion_usuario == 5: # OPCION 4 DEL MENU - CERRAR SISTEMA
            print("Cerrando sistema...")
            break
