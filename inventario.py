# Jesus Andres Ramos Legarda - 213022A_2204- Ingeniería Electronica
# 1. MATRIZ: 5 filas x 4 columnas
# [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    [101, "Cemento Gris", 25, 50],
    [102, "Varilla de 1/2", 45, 40],
    [103, "Arena Fina", 80, 100],
    [104, "Pintura Blanca", 30, 40],
    [105, "Tubos Conduit de 1/2", 8, 30]
]

# 2. FUNCION 1: Calcula cuanto falta
def cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 3. FUNCION 2: Clasifica la prioridad
def clasificar_prioridad(cantidad, stock_minimo):
    if cantidad == 0:
        return "Baja - No requiere pedido"
    elif cantidad > stock_minimo * 0.5:
        return "Alta"
    else:
        return "Media"

# 4. ESTRUCTURA REPETITIVA: Recorre la matriz fila por fila
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = cantidad_a_pedir(stock_actual, stock_minimo)
    prioridad = clasificar_prioridad(cantidad, stock_minimo)

    print(f"\n--- Articulo {codigo} - {nombre} ---")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock minimo: {stock_minimo}")
    print(f"Cantidad a pedir: {cantidad}")
    print(f"Prioridad: {prioridad}")

print("\nFin del programa")
