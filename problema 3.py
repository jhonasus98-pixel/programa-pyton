
# CODIGO DE FUENTE
# EJERCICIO 3
# AUTOR: JOHON ESTRADA
# CURSO: 21322-782 FUNDAMENTOS DE PROGRAMACION
# FECHA: MAYO
# PROGRAMA: CONTROL DE INVENTARIO

# =========================================
# SISTEMA DE REPOSICION DE INVENTARIO
# =========================================

# Funcion para calcular unidades necesarias
def calcular_reposicion(existencias, minimo):

    if existencias < minimo:
        return minimo - existencias

    return 0

# Matriz de productos
productos = [
    [201, "CONECTOR LC APC", 4, 10],
    [202, "CONECTOR LC UPC", 8, 5],
    [203, "CONECTOR SC APC", 2, 6],
    [204, "FILTRO DE AIRE", 12, 10],
    [205, "MICROSCOPIO", 1, 7]
]

print("======================================")
print("   CONTROL DE INVENTARIO EMPRESARIAL")
print("======================================")

# Recorrido de la matriz
for item in productos:

    codigo = item[0]
    nombre = item[1]
    existencias = item[2]
    minimo = item[3]

    # Llamado de funcion
    reposicion = calcular_reposicion(
        existencias,
        minimo
    )

    # Validacion del estado
    if reposicion > 0:
        estado = "REABASTECER"
    else:
        estado = "STOCK COMPLETO"

    # Mostrar resultados
    print("\nCodigo:", codigo)
    print("Producto:", nombre)
    print("Existencias:", existencias)
    print("Stock minimo:", minimo)
    print("Estado:", estado)
    print("Cantidad necesaria:", reposicion)

print("\n======================================")
print("      REPORTE FINALIZADO")
print("======================================")
