# Actividad 1
print("Actividad 1")
# Pedimos la edad del usuario
edad_usuario = int(input("Ingrese su edad: "))

# Usamos un bucle while para evitar que el usuario ingrese una edad menor a 0, el bucle while repite esa porción de código hasta que la condición ya no se cumpla.
while edad_usuario < 0:
    edad_usuario = int(input("Ingrese una edad valida: "))

# Asignamos una condición si es mayor de edad
if edad_usuario >= 18:
    print("Es mayor de edad")


# Actividad 2
print("Actividad 2")
# Pedimos al usuario su nota
nota_usuario = int(input("Ingrese su nota: "))

# Aplicamos una condición sobre la nota, si es mayor o igual a 6 imprime "Aprobado".
if nota_usuario >= 6:
    print("Aprobado")

# En cualquier otro caso imprime "Desaprobado"
else:
    print("Desaprobado")

# Actividad 3    
print("Actividad 3")
# Pedimos al usuario ingresar un numero par
numero_usuario = int(input("Ingrese un numero par: "))

# En caso de que el usuario ingrese un numero par, se le dará aviso imprimiendo "Ha ingresado un número par"
if numero_usuario % 2 == 0:
    print("Ha ingresado un número par")

# Actividad 4
print("Actividad 4")
# Le pedimos su edad al usuario
edad_usuario = int(input("Ingrese su edad: "))

# Imprimimos la categoria correspondiente a la edad del usuario usando if-elif
if edad_usuario < 12:
    print("Sos un niño/a.")
elif 12 <= edad_usuario < 18 :
    print("Sos un adolescente.")
elif 18 <= edad_usuario < 30 :
    print("Sos un adulto/a joven.")
elif edad_usuario >= 30 :
    print("Sos un adulto/a.")

# Actividad 5
print("Actividad 5")
# Pedimos al usuario una contraseña que tenga entre 8 y 14 caracteres (8 y 14 incluidos)
contraseña_usuario = input("Ingrese una contraseña de entre 8 y 14 carácteres: ")

# Contamos la cantidad de carácteres con la función len() que sirve para contar la cantidad de elementos de un iterable (carácteres dentro de una cadena de texto, elementos dentro de una lista, etc)
cantidad_letras = len(contraseña_usuario)

# Usamos el bucle while para pedir nuevamente una contraseña en caso de que no tenga entre 8 y 14 carácteres, usamos el not para invertir el valor y dejar de repetir el bucle cuando 
while not 8 <= cantidad_letras <= 14:
    print("Por favor, ingrese una contraseña de entre 8 y 14 carácteres")
    contraseña_usuario = input()
    cantidad_letras = len(contraseña_usuario)

print("Ha ingresado una contraseña correcta")

# Actividad 6
print("Actividad 6")
# Pedimos al usuario su consumo mensual de energía eléctrica en kilovatios (kWh)
consumo_usuario = int(input("Ingrese su consumo mensual de energía eléctrica en kilovatios (kWh): "))

# Imprimimos la categoria de consumo correspondiente al consumo del usuario usando if-elif
if consumo_usuario < 150:
    print("Consumo bajo")
elif 150 <= consumo_usuario <= 300 :
    print("Consumo medio")
elif consumo_usuario > 300 :
    print("Consumo alto")
if consumo_usuario >= 500:
    print("Considere medidas de ahorro energético")

    
    
# Actividad 7
print("Actividad 7")
# Pedimos una palabra o frase al usuario
texto_usuario = input("Ingrese una palabra o frase: ")

# Pasamos la palabra o frase a minuscula para solo tener que compararla con vocales en minuscula una sola vez, porque de no hacerlo, habria que comparar con AEIOU y aeiou por si termina en una vocal (raro pero posible)
texto_minus = texto_usuario.lower()

# Verificamos si la ultima letra ([-1] porque al buscar un elemento en un iterable por el indice [], si colocamos -1 es igual a contar desde el final hacia atras) es una vocal
if texto_minus[-1] in "aeiou":
    # En caso de que sea una vocal, le agregamos un "!" al final y lo imprimimos
    print(f"{texto_usuario}!")
# En caso contrario lo imprimimos tal cual
else:
    print(texto_usuario)

# Actividad 8
print("Actividad 8")
# Pedimos al usuario que ingrese su nombre
nombre_usuario = input("Ingrese su nombre: ")

# Le damos a elejir si quiere imprimir su nombre en mayusculas, minusculas, o con la mayuscula inicial.
print(f"Hola {nombre_usuario}!, elija una de las siguientes opciones:")
print("1. Si quiere su nombre en mayúsculas.")
print("2. Si quiere su nombre en minúsculas.")
print("3. Si quiere su nombre con la primera letra mayúscula.")

# Pedimos una opcion al usuario
opcion_usuario = int(input())

# Si el usuario elige la opción 1, se imprime el nombre del usuario en mayúsculas
if opcion_usuario == 1:
    # Pasamos el nombre a mayúsculas
    nombre_usuario = nombre_usuario.upper()
    
    # Lo imprimimos en pantalla
    print(nombre_usuario)

# Si el usuario elige la opción 2, se imprime el nombre del usuario en minúsculas
elif opcion_usuario == 2:
    # Pasamos el nombre a minúsculas
    nombre_usuario = nombre_usuario.lower()
    
    # Lo imprimimos en pantalla
    print(nombre_usuario)

# Si el usuario elige la opción 3, se imprime el nombre con la primer letra en mayúsculas
elif opcion_usuario == 3:
    # Ponemos el nombre con la primer letra en mayuúscula
    nombre_usuario = nombre_usuario.title()
    
    # Lo imprimimos en pantalla
    print(nombre_usuario)

# Actividad 9
print("Actividad 9")
# Le pedimos al usuario la magnitud de un terremoto
magnitud_usuario = float(input("Ingrese la magnitud de un terremoto: "))

# Imprimimos la categoria del terremoto con la escala de Richter en base a la magnitud que dio el usuario.
if magnitud_usuario < 3:
    print("Muy leve")
elif 3 <= magnitud_usuario < 4:
    print("Leve")
elif 4 <= magnitud_usuario < 5:
    print("Moderado")
elif 5 <= magnitud_usuario < 6:
    print("Fuerte")
elif 6 <= magnitud_usuario < 7:
    print("Muy fuerte")
elif magnitud_usuario >= 7:
    print("Extremo")

# Actividad 10
print("Actividad 10")
# Preguntamos al usuario si se encuentra en el hemisferio norte o hemisferio sur (N/S)
hemisferio_usuario = input("Ingrese el hemisferio en el que está ubicado (N/S): ")

# Pasamos el input a minúsculas para poder compararlo en caso de que se escriba en mayúsculas
hemisferio_usuario = hemisferio_usuario.lower()

# Pedimos la fecha en la que se encuentra el usario
print("Elija la fecha en la que se encuentra")
print("1. Desde el 21 de diciembre hasta el 20 de marzo. (incluidos)")
print("2. Desde el 21 de marzo hasta el 20 de junio. (incluidos)")
print("3.  Desde el 21 de junio hasta el 20 de septiembre. (incluidos)")
print("4. Desde el 21 de septiembre hasta el 20 de diciembre. (incluidos)")
fecha_usuario = int(input(""))

# DefinimoS las estaciones segun fecha y hemisferio
if hemisferio_usuario == "n":
    if fecha_usuario == 1:
        estacion = "invierno"
    elif fecha_usuario == 2:
        estacion = "primavera"
    elif fecha_usuario == 3:
        estacion = "verano"
    elif fecha_usuario == 4:
        estacion = "otoño"
        
if hemisferio_usuario == "s":
    if fecha_usuario == 1:
        estacion = "verano"
    elif fecha_usuario == 2:
        estacion = "otoño"
    elif fecha_usuario == 3:
        estacion = "invierno"
    elif fecha_usuario == 4:
        estacion = "primavera"

# Imprimimos por pantalla la estación en la que se encuentra el usuario
print(f"Estás en la estación: {estacion}")