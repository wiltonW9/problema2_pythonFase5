
# ==========================================
# SISTEMA  DE UN RESTAURANTE
# ==========================================

# 1. Matriz de productos del restaurante
# Formato: [Nombre, Categoria, Precio base]

menu = [
    ["Hamburguesa especial", "Hamburguesas", 25000],
    ["Hamburguesa clasica", "Hamburguesas", 18000],
    ["Pizza familiar", "Pizzas", 32000],
    ["Pizza personal", "Pizzas", 16000],
    ["Perro caliente", "Perros calientes", 22000],
    ["Limonada natural", "Bebidas", 8000]
]

# 2. Definir las condiciones de la promocion

CATEGORIA_OBJETIVO = "Hamburguesas"
UMBRAL_PRECIO = 26000
DESCUENTO = 0.15


# 3. Funcion para calcular el precio final

def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:

        descuento = precio_base * DESCUENTO
        precio_final = precio_base - descuento

    else:
        precio_final = precio_base

    return precio_final


# 4. Mostrar el menu y aplicar las promociones

print("\n========== MENU DEL RESTAURANTE ==========")

print(f"{'PRODUCTO':<25} {'PRECIO BASE':>15} {'PRECIO FINAL':>15}")

print("-" * 60)

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamar a la funcion para calcular el precio final
    precio_final = calcular_precio_final(categoria, precio_base)

    # Mostrar los resultados
    print(f"{nombre:<25} ${precio_base:>14,.0f} ${precio_final:>14,.0f}")

print("-" * 60)

print("\nPromocion aplicada en:")
print("Categoria:", CATEGORIA_OBJETIVO)
print("Descuento:", DESCUENTO * 100, "%")
print("Precio base mayor a: $", UMBRAL_PRECIO)
