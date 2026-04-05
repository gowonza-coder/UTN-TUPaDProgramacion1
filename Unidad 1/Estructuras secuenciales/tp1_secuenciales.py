print("Actividad 1")# Actividad 1
# Usamos la funcion print() para imprimir en pantalla "Hola Mundo!"
print("Hola mundo!")



print("Actividad 2")# Actividad 2
# Pedimos al usuario que ingrese su nombre
nombre = input("Ingrese su nombre: ")

# Saludamos al usuario
print(f"Hola {nombre}!")



print("Actividad 3")# Actividad 3
# Le pedimos al usuario sus datos
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = input("Ingrese su edad: ")
lugar_de_residencia = input("Ingrese su lugar de residencia: ")

# Imprimimos un saludo del usuario con sus datos
print(f"Hola soy {nombre} {apellido}, tengo {edad} años y vivo en {lugar_de_residencia}")



print("Actividad 4")# Actividad 4
# Pedimos al usuario el radio de un círculo
radio = int(input("Ingrese el radio de un círculo: "))


# Como la formula para sacar el area es : area = pi * radio**2...
pi = 3.14159
area = pi * radio**2

# omo la formula para sacar el perímetro es: perímetro = pi * diametro...
diametro = radio*2
perimetro = pi * diametro

# Imprimimos area y perímetro del círculo formado con el radio dado por el usuario
print(f"Dado el radio de {radio}cm, su area es:{area}cm^2 y su perimetro es: {perimetro}cm")



print("Actividad 5")# Actividad 5
# Pedimos al usuario una cantidad de segundos
segundos = int(input("Diga una cantidad de segundos: "))

# Imprimimos en pantalla la cantidad de horas que son esos segundos
horas = segundos / 60

print(f"{segundos} segundos son {horas} horas.")


print("Actividad 6")# Actividad 6
# Le pedimos un numero al usuario
numero = int(input("Ingrese un número: "))

# Le devolvemos la tabla de multiplicar de dicho numero
print(f"Esta es la tabla de multiplicar del numero {numero}")
print(f"1x{numero} = {1*numero}")
print(f"2x{numero} = {2*numero}")
print(f"3x{numero} = {3*numero}")
print(f"4x{numero} = {4*numero}")
print(f"5x{numero} = {5*numero}")
print(f"6x{numero} = {6*numero}")
print(f"7x{numero} = {7*numero}")
print(f"8x{numero} = {8*numero}")
print(f"9x{numero} = {9*numero}")
print(f"10x{numero} = {10*numero}")


print("Actividad 7")# Actividad 7
# Le pedimos al usuario 2 numeros enteros distintos de 0
numero1 = int(input("Ingrese un número entero distinto de 0: "))

numero2 = int(input("Ingrese otro número entero distinto de 0: "))

print(f"{numero1} + {numero2} = {numero1 + numero2}")
print(f"{numero1} : {numero2} = {numero1 / numero2}")
print(f"{numero1} x {numero2} = {numero1 * numero2}")
print(f"{numero1} - {numero2} = {numero1 - numero2}")


print("Actividad 8")# Actividad 8
# Le pedimos al usuario su peso y altura para calcular su IMC (Indice de Masa Muscular)
altura = float(input("Ingrese su altura en metros: "))
peso = float(input("Ingrese su peso en kilos: "))

imc = peso / altura**2

print(f"Su IMC es de {imc}")



print("Actividad 9")# Actividad 9
# Le pedimos al usuario una temperatura en gracos Celsius
grados_celsius = float(input("Ingrese una temperatura en gracos Celsius: "))

# Teniendo en cuenta la siguiente formula transformar los grados Celsius a Fahrenheit
grados_fahrenheit = 9/5 * grados_celsius + 32

# Imprimimos en pantalla los grados Celsius pasados a Fahrenheit
print(f"{grados_celsius}°C son {grados_fahrenheit}°F")


print("Actividad 10")# Actividad 10
# Le pedimos al usuario 3 numeros
n1 = int(input("Ingrese un número: "))
n2 = int(input("Ingrese otro número: "))
n3 = int(input("Ingrese otro número: "))

# Calculamos el promedio
promedio = (n1 + n2 + n3) / 3

# Imprimimos el promedio en pantalla
print(f"El promedio de los 3 números es: {promedio}")