
# =====================================================================
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de Inventario
# =====================================================================

def cantidad_a_pedir(actual, minimo):
    # Lógica de negocio utilizando condicionales explícitos
    if actual < minimo:
        return minimo - actual
    else:
        return 0

def informe(inventario):
    print(f"\n{'Artículo':<20} | {'Cantidad a Solicitar'}")
    print("-" * 45)
    
    # Desempaquetado de la matriz en el bucle
    for _, nombre, actual, minimo in inventario:
        pedido = cantidad_a_pedir(actual, minimo)
        print(f"{nombre:<20} | {pedido}")

# Bloque principal de ejecución
if __name__ == "__main__":
    inventario = [
        ["A001", "Teclado Mecánico", 12, 15],
        ["A002", "Mouse Óptico",     25, 20],
        ["A003", "Monitor Gamer",     3,  5],
        ["A004", "Auriculares",       8,  8],
        ["A005", "Memoria USB 64GB",  2, 10],
    ]

    informe(inventario)