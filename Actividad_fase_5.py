# Sebastian Ricardo Bernal Merchan 
# 213022_1045
# Ingenieria de sistemas
# Código Fuente: autoría propia

# 1. Definición de constantes de la lógica de negocio
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 30000
PORCENTAJE_DESCUENTO = 0.15

# 2. Matriz del menú: [Nombre del producto, Categoría, Precio base]
# Contiene 6 productos de diferentes categorías para validar todos los escenarios
menu_restaurante = [
    ["Bandeja Paisa", "Plato fuerte", 38000],           # Cumple ambas condiciones (Aplica 15%)
    ["Ajiaco Santafereño", "Plato fuerte", 28000],      # Solo cumple categoría (No aplica)
    ["Churrasco a la Parrilla", "Plato fuerte", 42000], # Cumple ambas condiciones (Aplica 15%)
    ["Jugo Natural de Lulo", "Bebida", 9000],           # No cumple ninguna (No aplica)
    ["Tiramisú de la Casa", "Postre", 18000],           # No cumple ninguna (No aplica)
    ["Tabla de Quesos", "Entrada", 35000]               # Solo cumple precio > 30000 (No aplica)
]


# 3. Función que calcula el precio final de un producto
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Evalúa si un producto aplica al 15% de descuento.
    Debe pertenecer a la categoría objetivo Y tener un precio base mayor al umbral.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# 4. Función que recorre la matriz y muestra el informe de salida
def generar_informe_promociones(menu):
    print("=" * 72)
    print("           INFORME DE PROMOCIONES DEL MENÚ DEL RESTAURANTE")
    print("=" * 72)
    print(f"Promoción activa: 15% de descuento en '{CATEGORIA_OBJETIVO}' mayores a ${UMBRAL_PRECIO:,.0f}")
    print("-" * 72)
    print(f"{'Producto':<28} {'Precio Base':>15} {'Precio Final':>15}   {'Estado'}")
    print("-" * 72)

    # Estructura repetitiva para recorrer cada producto (fila) de la matriz
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamado a la función de cálculo
        precio_final = calcular_precio_final(
            categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )

        # Indicador visual para saber si aplicó promoción
        if precio_final < precio_base:
            estado = "15% OFF"
        else:
            estado = "Sin desc."

        print(f"{nombre:<28} ${precio_base:>14,.0f} ${precio_final:>14,.0f}   {estado}")

    print("=" * 72)


# 5. Ejecución principal del programa
generar_informe_promociones(menu_restaurante)