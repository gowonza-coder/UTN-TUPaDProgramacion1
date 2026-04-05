# Ejercicio 1 - "Caja del Kiosco"
# Objetivo: Simular una compra con validaciones y cálculo de total.

# 1. Le pedimos un nombre de usuario al cliente
username = input("Ingrese un nombre de usuario: ")

# Usamos un bucle while para asegurarnos de que el usuario solo contenga letras
while  username.isalpha() == False or len(username) == 0:
    username = input("ERROR. Ingrese un nombre de usuario válido: ")

# 2. Le pedimos cantidad de productos a comprar
cantidad = input("Ingrese la cantidad de productos que va a comprar: ")

# Validamos que sea un numero y que sea un entero positivo
while cantidad.isdigit() == False or int(cantidad) <= 0:
    cantidad = int(input("Ingrese una cantidad real de productos que va a comprar: "))

# 3. Pedimos datos de cada producto
# Creamos las listas para guardar los datos de los productos
precios = []
precios_descuento = [] # Para guardar los precios con el descuento hecho
descuentos = []

for p in range(int(cantidad)):
    print(f"Ingrese los datos del producto {p+1}")
    precio = int(input("Precio:"))
    # Guardamos el precio
    precios.append(precio)
    descuento = input("Tiene descuento? (S/N): ")
    # Validamos que escriba correctamente S o N en minuscula o mayuscula
    while descuento not in ("S","s","N","n"):
        descuento = input("Tiene descuento? (Responda con S o N): ")
    # Guardamos el descuento
    descuentos.append(descuento)
    # Si el producto tiene descuento le aplicamos un descuento del 10% (multiplicando por 0.9)
    if descuento in ("S","s"):
        precio = precio * 0.9
    precios_descuento.append(precio)

# 4. Mostrar resumen de compra
promedio_por_producto = float(sum(precios) / len(precios))

print(f"Cliente: {username}")
print(f"Cantidad de productos: {cantidad}")
for p in range(int(cantidad)):
    print(f"Producto {p+1} - Precio: {precios[p]}  Descuento (S/N): {descuentos[p]}")
print(f"Total sin descuentos: ${sum(precios)}")
print(f"Total con descuentos: ${sum(precios_descuento)}")
print(f"Ahorro: ${sum(precios) - sum(precios_descuento)}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")
