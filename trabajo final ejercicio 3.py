
# Programa: Control de inventario y reabastecimiento
# Problema 3 - Fase 5
# Curso: Fundamentos de Programación

# Matriz con información de los artículos:
# [Codigo, Nombre, Stock actual, Stock minimo requerido]

inventario = [
    [101, "Mouse", 8, 15],
    [102, "Teclado", 12, 10],
    [103, "Monitor", 3, 6],
    [104, "Audifonos", 20, 12],
    [105, "Disco duro", 4, 10]
]


# Funcion para calcular la cantidad que se debe solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Programa principal
print("==========================================")
print("       INFORME DE CONTROL DE INVENTARIO")
print("==========================================")

print("{:<10} {:<15} {:<15}".format(
    "Codigo", "Articulo", "Cantidad a pedir"
))

print("------------------------------------------")

# Recorrer la matriz y calcular el reabastecimiento
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("{:<10} {:<15} {:<15}".format(
        codigo, nombre, cantidad
    ))

print("------------------------------------------")
print("Proceso de inventario finalizado.")
print("==========================================")
