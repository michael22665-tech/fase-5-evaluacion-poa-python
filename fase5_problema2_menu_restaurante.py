"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
estudiante:michelle brian mercado salas 
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Formato de cada fila de la matriz:
    [Nombre del producto, Categoría, Precio base]
"""

# ---------------------------------------------------------------
# Constantes de la lógica de negocio (definidas previamente)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoría que recibe la promoción
UMBRAL_PRECIO = 30000                   # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15             # 15 %

# ---------------------------------------------------------------
# Matriz del menú (7 productos, 4 categorías distintas)
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Platos fuertes", 40000],
    ["Mojarra frita",       "Platos fuertes", 38000],
    ["Churrasco",           "Platos fuertes", 28000],
    ["Sancocho de gallina", "Sopas",          30000],
    ["Limonada de coco",    "Bebidas",         9000],
    ["Tres leches",         "Postres",        12000],
    ["Arroz con leche",     "Postres",         6000],
]


# ---------------------------------------------------------------
# Módulos (funciones)
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.

    Aplica el descuento del 15 % solo si el producto pertenece a la
    categoría objetivo Y su precio base es mayor al umbral.
    En cualquier otro caso mantiene el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return round(precio_base * (1 - PORCENTAJE_DESCUENTO), 2)
    return precio_base


def formato_pesos(valor):
    """Devuelve el valor como texto en pesos, con punto como separador de miles."""
    return "$" + f"{valor:,.0f}".replace(",", ".")


def mostrar_informe(matriz, categoria_objetivo, umbral):
    """Recorre la matriz y muestra nombre, precio base y precio final."""
    print("=" * 62)
    print("        MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15 %")
    print("=" * 62)
    print(f"Categoría objetivo: {categoria_objetivo}")
    print(f"Umbral de precio:   mayor a {formato_pesos(umbral)}")
    print("-" * 62)
    print(f"{'Producto':<22}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 62)

    productos_con_descuento = 0
    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(categoria, precio_base,
                                             categoria_objetivo, umbral)

        marca = ""
        if precio_final < precio_base:
            marca = "  (promo)"
            productos_con_descuento += 1

        print(f"{nombre:<22}{formato_pesos(precio_base):>14}"
              f"{formato_pesos(precio_final):>16}{marca}")

    print("-" * 62)
    print(f"Productos con promoción aplicada: {productos_con_descuento}")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
