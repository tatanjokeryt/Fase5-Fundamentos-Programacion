# Programa: Promocion de productos de un restaurante

# Matriz de productos: [Nombre, Categoria, Precio base]
menu = [
    ["Hamburguesa especial", "Platos principales", 35000],
    ["Pizza familiar", "Platos principales", 45000],
    ["Pasta carbonara", "Platos principales", 28000],
    ["Limonada natural", "Bebidas", 8000],
    ["Brownie", "Postres", 12000],
    ["Ensalada Cesar", "Platos principales", 32000]
]

# Parametros de la promocion
categoria_objetivo = "Platos principales"
umbral = 30000
descuento = 0.15

# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final

# Mostrar informe
print("========== MENU DEL RESTAURANTE ==========")
print("Promocion: 15% de descuento")
print("Categoria objetivo:", categoria_objetivo)
print("Precio base superior a:", umbral)
print("------------------------------------------")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", int(precio_final))
    print("------------------------------------------")

print("========== FIN DEL INFORME ===============")