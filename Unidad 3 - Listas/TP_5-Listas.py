from random import choice

# Actividad 1
# Creamos la lista de con las notas de 10 estudiantes
notas_estudiantes = [9,10,6,10,7,5,8,8,4,9]


nota_alta = 0 # Creamos la variable de la nota alta para compararlas entre si en un bucle for, iniciamos en 0
nota_baja = 10 # Iniciamos en 10

print("Estas son todas las notas de los estudiantes:")
for n in notas_estudiantes:
    print(n)
    if n > nota_alta: # Comparamos para ver si n es mas alta que nota_alta
        nota_alta = n
    if n < nota_baja: # Comparamos para ver si n es mas baja que nota_baja
        nota_baja = n


promedio = sum(notas_estudiantes) / len(notas_estudiantes)

print(f"El promedio de las notas es {promedio}")
print(f"La nota más alta es {nota_alta}")
print(f"La nota más baja es {nota_baja}")


# Actividad 2
productos = [] # Creamos una lista vacía de productos

# Con un bucle for pedimos al usuario que agregue productos a la lista
for p in range(5):
    productos.append(input("Ingrese un producto: ")) # Los ingresamos a la lista con el método append

productos_ordenados = sorted(productos) # Ordenamos la lista de productos con la función sorted()

contador = 1 # Iniciamos un contador para mostrar los productos de forma mas estética

for p in productos_ordenados: # Mostramos los productos
    print(f"{contador}. {p}")
    contador += 1

eliminado = input("¿Que producto desea eliminar?: ")

productos_ordenados.remove(eliminado) # Eliminamos el producto de la lista

productos_ordenados = sorted(productos_ordenados) # Volvemos a ordenar el producto

contador = 1 # Reiniciamos el contador
for p in productos_ordenados: # Mostramos la lista actualizada
    print(f"{contador}. {p}")
    contador += 1
    

# Actvidad 3
print("Se va a generar una lista de 15 numeros aleatorios.")

numeros_azar = [] # Creamos una lista para agregar numeros al azar

numeros_pares = [] # Creamos una lista para agregar los numeros pares

numeros_impares = [] # Creamos una lista para agregar los numeros impares



for x in range(15): # Creamos un bucle for con range(15) para agregar 15 numeros a la lista
    
    n = choice(range(1, 101)) # Pedimos aleatoriamente un numero entre 1 y 100
    
    numeros_azar.append(n) # Lo agregamos a la lista

    if n % 2 == 0: # Si es par, lo agregamos a la lista de pares
        numeros_pares.append(n)
    else: # Si no es par, lo agregamos a la lista de impares
        numeros_impares.append(n)
        
print(f"Cantidad de pares: {len(numeros_pares)} Cantidad de impares: {len(numeros_impares)}")


# Actividad 4
datos = [1,3,5,3,7,1,9,5,3] # Lista de datos con valores repetidos

datos_sin_repetidos = [] # Creamos una lista para agregar solo elementos unicos

for d in datos: # Un bucle para filtrar los elementos
    if d not in datos_sin_repetidos:
        datos_sin_repetidos.append(d) # Asumo que si busco debe existir una función, pero esto me gustó más
    else:
        pass

print(datos_sin_repetidos)


# Actividad 5
estudiantes = ["Gonzalo","Joaquin","Lia","Agustin","Pedro","Cecilia","Lautaro","Matias"] # Creamos la lista de los estudiantes presentes
print(estudiantes) # Mostramos la lista

opcion = input("1) Agregar un nuevo estudiante  2) Eliminar uno existente: ")

while not opcion.isdigit() or not 1 <= int(opcion) <= 2: # Validamos que sea un numero y que sea 1 o 2
    print("Error. Ingrese un número válido.")
    opcion = input("1) Agregar un nuevo estudiante  2) Eliminar uno existente: ")

opcion = int(opcion)


if opcion == 1:
    print(estudiantes)
    estudiantes.append(input("Ingrese el nombre del estudiante: "))
elif opcion == 2:
    print(estudiantes)
    estudiantes.remove(input("Ingrese el nombre del estudiante: "))
    
print(estudiantes)

# Actividad 6
numeros = [1,5,7,4,6,5,3] # Creamos una lista  con 7 numeros

# Usamos el metodo insert para colocar el ultimo elemento en el primer indice y correr todos a la derecha
numeros.insert(0,numeros[-1])

print(numeros)


# Actividad 7
# Creamos la matriz de las temperaturas
matriz_temperaturas = [[17, 20], [16, 21], [13, 20], [12, 22], [14, 22], [16, 23], [16, 22]]
# Estructurado tal que asi lista[[minima1,maxima1], [minima2, maxima2]]. etc.


temperaturas_minimas = 0 # Iniciamos en 0 la suma de temperaturas minimas
temperaturas_maximas = 0 # Iniciamos en 0 la suma de temperaturas maximas

for t in matriz_temperaturas: # Usamos un bucle for para sumar cada temperatura correspondiente
    temperaturas_minimas += t[0] 
   
    temperaturas_maximas += t[1]

promedio_minimas = temperaturas_minimas / len(matriz_temperaturas[1:]) # Sacamos el promedio de las minimas

promedio_maximas = temperaturas_maximas / len(matriz_temperaturas[1:]) # Sacamos el promedio de las maximas

# Ahora buscamos el dia con mayor amplitud termica

amplitud = 0 # Decidi hacerlo de esta forma porque si compara una lista con un entero me daba error
dia_mas_amplio = None

for x in matriz_temperaturas[1:]:
    if int(x[1] - x[0]) > amplitud: # Si la diferencia de el elemento que está recorriendo es mayor a la que ya estaba, entonces la reemplaza
        dia_mas_amplio = x
print(f"El dia más amplio registró las siguientes temperaturas: {dia_mas_amplio}") # Mostramos el resultado


# Actividad 8
notas_estudiantes = [[7,8,8],[5,9,7],[7,6,7],[9,9,10],[9,7,9]] # Lista de notas de estudiantes

materia_promedio1 = 0 # Iniciamos en 0 las sumas para el promedio
materia_promedio2 = 0
materia_promedio3 = 0

promedios_estudiantes = [] # Creamos una lista vacia para agregar los promedios


for x in notas_estudiantes:
    promedio = sum(x) / 3 # Calculamos el promedio
    promedios_estudiantes.append(promedio) # Agregamos el promedio a la listaa
    
    materia_promedio1 += x[0] # Sumamos nota a materia1
    materia_promedio2 += x[1] # Sumamos nota a materia2
    materia_promedio3 += x[2] # Sumamos nota a materia3

materia_promedio1 = materia_promedio1 / 5 # Sacamos el promedio de las materias
materia_promedio2 = materia_promedio2 / 5
materia_promedio3 = materia_promedio3 / 5

promedios_materias = [materia_promedio1, materia_promedio2, materia_promedio3] # Los agregamos a una lista para mostrarlos los promedios juntos

print(f"Los estudiantes tienen los siguientes promedios: {promedios_estudiantes}")
print(f"Las materias tienen los siguientes promedios: {promedios_materias}")


# Actividad 9
# Creamos el tablero para el Ta Te Ti ("-" = casilla libre)
tateti = [["-", "-", "-"], ["-", "-", "-"], ["-", "-", "-"]]

# Le pedimos al usuario1 que elija con qué va a jugar X o O

usuario1 = input("Elija con que va a jugar X o O: ")

while usuario1 not in ["X", "x", "O", "o"]:
    usuario1 = input("Elija con que va a jugar X o O: ")

if usuario1 in ["X", "x"]:
 usuario1 = "X"
 usuario2 = "O"
elif usuario1 in ["O", "O"]:
 usuario1 = "O"
 usuario2 = "X"

# Inicamos el turno en 1, cuando sea impar es turno del jugador 1, cuando es par es turno del jugador 2
turno = 1

# Iniciamos el juego con máximo de 9 movimientos (hasta llenar las casillas)
while turno <= 9:

    # Revisamos de quien es el turno
    if turno % 2 != 0:
        jugador_actual = usuario1
    else:
        jugador_actual = usuario2

    # Mostramos el tablero antes de jugar
    print(tateti[0])
    print(tateti[1])
    print(tateti[2])

    # Pedimos que ingrese su jugada
    jugada = input(f"Ingrese donde colocar la {jugador_actual} (fila,columna): ")

    # Validamos que sea una jugada válida
    while not len(jugada) == 3 or not jugada[1] == "," or not (1 <= int(jugada[0]) <= 3 and 1 <= int(jugada[2]) <= 3):
        print("Error. Coloque una ubicacion valida (sin espacios y con coma).")
        jugada = input(f"Ingrese donde colocar la {jugador_actual} (fila,columna): ")

    fila = int(jugada[0]) - 1  # Se espera que el usuario ingrese una cadena de texto tal que asi "x,y" siendo x fila e y columna, osea, primer y tercer caracter de la cadena
    columna = int(jugada[2]) - 1 # Le restamos 1 porque los indices de la lista empiezan en 0

    # Validamos que la casilla esté libre
    while tateti[fila][columna] != "-":
        print("Esa casilla  está ocupada.")

        jugada = input(f"Ingrese otra posicion para la {jugador_actual}: ")

        # Volvemos a validar
        while not len(jugada) == 3 or not jugada[1] == "," or not (1 <= int(jugada[0]) <= 3 and 1 <= int(jugada[2]) <= 3):
            print("Error. Coloque una ubicacion valida (sin espacios y con coma).")
            jugada = input(f"Ingrese donde colocar la {jugador_actual} (fila,columna): ")

        fila = int(jugada[0]) - 1
        columna = int(jugada[2]) - 1

    # Colocamos la ficha en el tablero
    tateti[fila][columna] = jugador_actual

    # Le pasamos el turno al otro jugador
    turno += 1

# Cuando la condición del while termine (se llene el tablero) se muestra por ultima vez el tablero
print(tateti[0])
print(tateti[1])
print(tateti[2])

print("Juego terminado (tablero lleno)")


# Actividad 10
# Creamos la matriz de ventas (4 productos x 7 días)

matriz_ventas = [[1, 3, 5, 2, 0, 4, 2],  [5, 1, 3, 0, 2, 2, 4], [1, 0, 5, 4, 3, 1, 2], [4, 5, 0, 1, 3, 2, 5]]


# 1. Mostramos el total vendido por cada producto

print("Total vendido por cada producto:")

# Recorremos la lista de productos
for i in range(len(matriz_ventas)):
    
    total = 0  # acumulador para sumar las ventas de un producto
    
    # Recorremos cada venta del producto en cada dia con el indice 
    for venta in matriz_ventas[i]:
        total += venta  # sumamos las ventas
    
    # Mostramos el total del producto actual
    print(f"Producto {i+1}: {total}")


# 2. Mostramos el día con mayores ventas totales

mayor_venta = 0   # guarda el mayor total de ventas
dia_mayor = 0     # guarda el índice del día con mayor venta

# Recorremos cada día
for d in range(7): # usamos range(7) porque queremos recorrer 7 dias
    
    total_dia = 0  # acumulador para sumar las ventas de TODOS los productos en ese día
    
    # Recorremos cada producto para ese día
    for producto in range(4):
        total_dia += matriz_ventas[producto][d]  # sumamos la venta de cada producto en ese día
    
    # Comparamos si este día tiene más ventas que el dia de mayor venta
    if total_dia > mayor_venta:
        mayor_venta = total_dia   # actualizamos el máximo
        dia_mayor = d           # guardamos el índice del día
    
# Mostramos el resultado (sumamos 1 porque nos va a devolver los indices que inician desde el 0)
print(f"El día con mayores ventas fue el día {dia_mayor + 1} con {mayor_venta} ventas")


# 3. Indicamos cuál fue el producto más vendido en la semana

mayor_producto = 0           # guarda la cantidad de ventas del producto mas vendido
producto_mas_vendido = 0    # guarda el índice del producto mas vendido

# Recorremos cada producto
for i in range(4):
    
    total = 0  # acumulador para sumar todas las ventas del producto
    
    # Recorremos todas las ventas de ese producto
    for venta in matriz_ventas[i]:
        total += venta  # sumamos
    
    # Comparamos si este producto vendió más que el producto mas vendido
    if total > mayor_producto:
        mayor_producto = total          # actualizamos el máximo
        producto_mas_vendido = i        # guardamos el índice del producto

# Mostramos el resultado
print(f"El producto más vendido fue el producto {producto_mas_vendido + 1} con {mayor_producto} ventas")


# Actividad 11
# Creamos una lista con los nombres de 10 estudiantes
estudiantes = ["Juan", "Maria", "Pedro", "Lucia", "Sofia", "Mateo", "Valentina", "Lucas", "Camila", "Tomas"]

# Le pedimos al usuario que ingrese un nombre para buscarlo
nombre_buscar = input("Ingrese el nombre a buscar: ")

# Creamos una variable para definir si se encontró
encontrado = False

# Recorremos la lista de estudiantes
for i in range(len(estudiantes)): # Usamos len en caso de que se quiera modificar la cantidad de estudiantes
    
    # Comparamos el nombre ingresado con el de la lista
    if estudiantes[i].lower() == nombre_buscar.lower(): # usamos el método .lower() para comparar sin necesidad de que el usuario respete mayúsculas
        
        # Si coincide, mostramos la posición
        print(f"El nombre se encuentra en la posición {i}")
        
        encontrado = True  # marcamos que lo encontramos
        
        break  # salimos del bucle porque ya lo encontramos


# Si después de recorrer toda la lista no lo encontramos
if encontrado == False:
    print("El nombre no se encuentra en la lista")
    
    
# Actividad 12
numeros = [] # Creamos una lista vacía para guardar los números

# Le pedimos al usuario que ingrese 8 números enteros
for i in range(8):
    
    # Pedimos el número
    num = int(input(f"Ingrese el número {i+1}: "))
    
    # Lo agregamos a la lista
    numeros.append(num)


# Mostramos la lista original
print(f"Lista original: {numeros}")

# Mostramos la lista ordenada de menor a mayor

# Usamos sorted() que devuelve una nueva lista ordenada
orden_ascendente = sorted(numeros)

print(f"Lista ordenada de menor a mayor: {orden_ascendente}")


# Mostramos la lista ordenada de mayor a menor

# Usamos sorted() con el parámetro reverse=True para invertir el orden
orden_descendente = sorted(numeros, reverse=True)

print(f"Lista ordenada de mayor a menor: {orden_descendente}")


# Actividad 13

# Creamos la lista de puntajes
puntajes = [450, 1200, 875, 990, 300, 1500, 640]


# Mostramos la lista de puntajes
print("Lista de puntajes: ")
print(puntajes)


# 1. Mostramos el puntaje más alto y el más bajo

mayor = 0 # iniciamos en 0 para comparar
menor = 0 # lo mismo para el menor

# Recorremos la lista para comparar los valores
for puntaje in puntajes:
    
    # Si encontramos un valor mayor que el mayor actual, lo guardamos
    if puntaje > mayor:
        mayor = puntaje
    
    # Si encontramos un valor menor que el menor actual, lo guardamos
    if puntaje < menor:
        menor = puntaje


# Mostramos los resultados
print(f"El puntaje más alto es: {mayor}")
print(f"El puntaje más bajo es: {menor}")


# 2. Mostramos la lista ordenada de mayor a menor (ranking)

# Usamos sorted con reverse=True para ordenar de mayor a menor
ranking = sorted(puntajes, reverse=True)

print(f"Ranking de mayor a menor: {ranking}")


# 3. Indicamos en qué posición del ranking está el puntaje 990

# Podemos usar el el metodo index() o recorrer con un bucle for y comparar

contador = 0 # Contador para pasar indice por indice
for n in range(len(puntajes)): # Hacemos un bucle la cantidad de veces igual a elementos tenga la lista
    if puntajes[n] == 990:
        posicion = n
    else:
        pass
    contador += 1

# Mostramos el resultado
print(f"El puntaje 990 se encuentra en la posición {posicion} del ranking")