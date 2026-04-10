# Ejercicio 2 — “Acceso al Campus y Menú Seguro”
# Objetivo: Login con intentos + menú de acciones con validación estricta.

# 1. Definimos las credenciales del alumno

usuario = "alumno"
clave_correcta = "python123"

# 2. Permitimos al usuario ingresar sus credenciales con un máximo de 3 intentos
acceso = "sin acceso"
intentos = 1

usuario_ingresado = None
clave_ingresada = None

#3 Si el contador de intentos supera la 3ra vez, se muestra "Cuenta bloqueada"
while usuario_ingresado != usuario or clave_ingresada != clave_correcta:
    if intentos > 3:
        acceso = "denegado"
        print("Cuenta bloqueada")
        break
    usuario_ingresado = input(f"Intento {intentos}/3 - Usuario: ")
    clave_ingresada = input("Clave: ")
    
    if usuario_ingresado == usuario and clave_ingresada == clave_correcta:
        acceso = "aceptado"
        break
    intentos += 1

#4. En caso de acceder, mostramos un menú que se repite hasta elegir la opcion de salir.
if acceso == "aceptado":
    opcion_usuario = 0
    while opcion_usuario != 4:
        print("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion_usuario = input("Opción: ")
        
        
        if not opcion_usuario.isdigit(): # 4. Validamos que sea un numero...
            print("Error: ingrese un número válido.")
            continue
        
        opcion_usuario = int(opcion_usuario)
           
        
        if not (1 <= opcion_usuario <= 4): # 4. Y validamos que esté entre 1 y 4...
            print("Error: opción fuera de rango.")
        else:
            if opcion_usuario == 1:
                print("Inscripto")
            elif opcion_usuario == 2:
                nueva_clave = input("Nueva clave: ")
                if len(nueva_clave) < 6 :
                    print("Error: mínimo 6 caracteres.")
                    continue
                confirmacion_clave = input("Repita su nueva clave: ")
                
                if nueva_clave != confirmacion_clave:
                    print("Las claves no coinciden.")
                else:
                    clave_correcta = nueva_clave
                
            elif opcion_usuario == 3:
                print("'El éxito no es la clave de la felicidad. La felicidad es la clave del éxito. Si amas lo que haces, tendrás éxito', Albert Schweitzer")
