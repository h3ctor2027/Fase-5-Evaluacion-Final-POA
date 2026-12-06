# Curso: Fundamentos de Programación (213022B_2204)
# Tutor: Luis Hernando Alzate Manotas
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción en menú de restaurante

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando un 15 % de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def mostrar_informe(menu, categoria_objetivo, umbral):
    """
    Recorre la matriz del menú e imprime el nombre, precio base y precio final
    de cada producto.
    """
    print("=" * 65)
    print(f"INFORME DE PROMOCIONES DEL RESTAURANTE")
    print(f"Promoción: 15% dcto en '{categoria_objetivo}' con precio > ${umbral:,.0f}")
    print("=" * 65)
    print(f"{'Producto':<25} {'Precio Base':>15} {'Precio Final':>18}")
    print("-" * 65)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral
        )

        print(f"{nombre:<25} ${precio_base:>14,.0f} ${precio_final:>17,.0f}")

    print("=" * 65)


def main():
    # Matriz con al menos 6 productos: [Nombre, Categoría, Precio base]
    menu = [
        ["Bandeja Paisa", "Plato Fuerte", 38000],
        ["Ajiaco Santafereño", "Plato Fuerte", 32000],
        ["Pasta Carbonara", "Plato Fuerte", 28000],
        ["Limonada de Coco", "Bebida", 12000],
        ["Vino Tinto Reserva", "Bebida", 45000],
        ["Tiramisú", "Postre", 18000],
        ["Empanadas x4", "Entrada", 14000]
    ]

    # Parámetros de la promoción
    categoria_objetivo = "Plato Fuerte"
    umbral_precio = 30000

    # Llamado al procedimiento para mostrar resultados
    mostrar_informe(menu, categoria_objetivo, umbral_precio)


# Punto de entrada del programa
if __name__ == "__main__":
    main()