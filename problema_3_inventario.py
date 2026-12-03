def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene código, nombre, stock actual y stock mínimo.
    inventario = [
        ["A001", "Conectores RJ45", 12, 30],
        ["A002", "Cable UTP", 25, 25],
        ["A003", "Patch cords", 18, 10],
        ["A004", "Rosetas de red", 0, 8],
        ["A005", "Switches", 3, 5],
    ]

    print("Informe de reabastecimiento")
    print("Artículo | Unidades a pedir")

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre} | {cantidad}")


if __name__ == "__main__":
    main()
