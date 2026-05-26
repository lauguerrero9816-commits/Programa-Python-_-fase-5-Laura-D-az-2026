# Laura Daniela Díaz Guerrero
# Menú para restaurante

#matriz de los productos :[Nombre, categoría, precio base]
productos = [
    ["Hamburguesa", "Comida", 15000],
    ["Pizza", "Comida", 20000],
    ["Ensalada", "Ensaladas", 12000],
    ["Sopa", "Sopas", 8000],
    ["ensalada", "saludable", 13000],
    ["postre", "dulce", 9000]
]
#condiciones de la promoción

categoria_objetivo = "Comida"
umbral_precio = 10000
descuento = 0.15

#Función para  calcular el precio final con descuento
def calcular_precio_final(producto):
    nombre, categoria, precio_base = producto
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return precio_final
#mostrar resultados
print("MENU CON PROMOCON\n")
for producto in productos:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(producto)
    print(f"producto{nombre}")
    print(f" Categoria: {categoria}")
    print(f" Precio final: ${precio_final:.0f}")
    print("-------------------")