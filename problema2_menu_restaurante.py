# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Estudiante: Beckenbauer Buitrago Gelves

Problema 2: Promoción sobre el menú de un restaurante.

El menú se guarda en una matriz donde cada fila tiene el formato:
    [Nombre del producto, Categoría, Precio base]

Regla de negocio:
    Se aplica un 15 % de descuento a los productos que
    pertenezcan a la CATEGORÍA OBJETIVO y cuyo precio base
    sea MAYOR al UMBRAL definido. Si no se cumplen ambas
    condiciones, el precio final es igual al precio base.
"""

# ---------------------------------------------------------------
# Constantes de la promoción (valores previamente definidos)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría a la que aplica la promoción
UMBRAL_PRECIO = 25000                 # precio base mínimo (en pesos) que debe superarse
PORCENTAJE_DESCUENTO = 0.15           # 15 % de descuento

# ---------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Plato fuerte", 32000],
    ["Ajiaco santafereño",   "Plato fuerte", 28000],
    ["Arroz con pollo",      "Plato fuerte", 22000],
    ["Empanadas x3",         "Entrada",      9000],
    ["Patacón con hogao",    "Entrada",      12000],
    ["Limonada de coco",     "Bebida",       8500],
    ["Jugo natural",         "Bebida",       6000],
    ["Postre de natas",      "Postre",       10500],
]


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.

    Parámetros:
        categoria (str): categoría del producto.
        precio_base (float): precio base del producto.
        categoria_objetivo (str): categoría a la que aplica la promoción.
        umbral (float): precio que debe superarse para recibir el descuento.

    Retorna:
        float: precio con 15 % de descuento si cumple ambas condiciones;
               en caso contrario, el mismo precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - PORCENTAJE_DESCUENTO)
    return precio_base


def formato_pesos(valor):
    """Devuelve el valor con separador de miles al estilo colombiano: $ 32.000"""
    return "$ " + f"{valor:,.0f}".replace(",", ".")


def mostrar_informe(matriz, categoria_objetivo, umbral):
    """Recorre la matriz del menú y muestra el informe de precios."""
    print("=" * 72)
    print("        RESTAURANTE - INFORME DE PRECIOS CON PROMOCIÓN")
    print("=" * 72)
    print(f"Categoría objetivo : {categoria_objetivo}")
    print(f"Umbral de precio   : mayor a {formato_pesos(umbral)}")
    print(f"Descuento aplicado : {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print("-" * 72)
    print(f"{'Producto':<22}{'Categoría':<15}{'Precio base':>12}{'Precio final':>14}  Promo")
    print("-" * 72)

    productos_con_descuento = 0
    total_base = 0
    total_final = 0

    # Estructura repetitiva: se recorre cada fila de la matriz
    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral)

        if precio_final < precio_base:
            marca = "Sí"
            productos_con_descuento += 1
        else:
            marca = "No"

        total_base += precio_base
        total_final += precio_final

        print(f"{nombre:<22}{categoria:<15}{formato_pesos(precio_base):>12}"
              f"{formato_pesos(precio_final):>14}  {marca}")

    print("-" * 72)
    print(f"Productos con promoción : {productos_con_descuento} de {len(matriz)}")
    print(f"Ahorro total del menú   : {formato_pesos(total_base - total_final)}")
    print("=" * 72)


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
