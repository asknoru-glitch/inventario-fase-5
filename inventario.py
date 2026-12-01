inventario = [
    ["A01", "Teclado", 3, 10],
    ["A02", "Mouse", 8, 5],
    ["A03", "Diadema", 6, 6],
    ["A04", "Cable HDMI", 2, 8],
    ["A05", "Adaptador USB", 0, 4]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


for codigo, nombre, stock_actual, stock_minimo in inventario:
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: {cantidad} unidades a pedir")
    
