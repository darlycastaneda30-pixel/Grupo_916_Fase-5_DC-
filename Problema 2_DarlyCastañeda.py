# Darly Julieth Castañeda Silva
# Grupo_916
# Ingenieria de sistemas
# Codigo de fuente: Autoria propia
# ------------------ RESTAURANTE SELERNY ------------------
menu = [
    ["Pechuga en salsa BBQ", "Plato fuerte", 35000],
    ["Chuleta de cerdo a la plancha", "Plato fuerte", 45000],
    ["Aros de cebolla", "Entrada", 15000],
    ["Mini empanadas con salsa", "Entrada", 18000],
    ["Ensalada de atun y camarones", "Saludable", 40000],
    ["Ensalada de vegetales al vapor", "Saludable", 38000],
    ["Limonada de coco", "Bebida", 12000],
    ["Limonada cerezada", "Bebida", 14000],
    ["Postre de limon", "Postre", 8000],
    ["Leche asada", "Postre", 8500],
]

# Promoción mes de la madre
categoria_objetivo = "Plato fuerte"   
umbral_precio = 30000
descuento = 0.15


# Validaciones de datos
def calcular_precio_final(producto, categoria_objetivo, umbral_precio, descuento):
    if len(producto) != 3:
        raise ValueError("El producto no tiene la estructura correcta [Nombre, Categoría, Precio Base].")
    
    nombre, categoria, precio_base = producto
    
    if not isinstance(precio_base, (int, float)):
        raise TypeError(f"El precio base de {nombre} debe ser numérico.")
    
    if precio_base <= 0:
        raise ValueError(f"El precio base de {nombre} debe ser mayor a 0.")
    
    # función para calcular el precio final con descuento
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return precio_final     


# menú
def mostrar_menu(menu, categoria_objetivo, umbral_precio, descuento):
    print("-" * 90)
    print("{:^90}".format("Bienvenidos al restaurante Selerny"))
    print("Por el mes de la madre tenemos una gran promoción ¡NO TE LA PIERDAS!".center(90))
    print("-" * 90)
        
    print("{:<30} {:<15} {:<15} {:<15}".format("Producto", "Categoría", "Precio Base", "Precio Final"))
    print("-" * 90)
    for producto in menu:
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio, descuento)
        print("{:<30} {:<15} {:<15} {:<15}".format(
            producto[0], producto[1], producto[2], round(precio_final, 2)))


# Comprar producto 
def comprar_producto(menu, categoria_objetivo, umbral_precio, descuento):
    while True:
        nombre_producto = input("\nIngresa el nombre del producto que deseas comprar (o escribe 'salir' para terminar): ").lower().strip()
        
        if nombre_producto == "salir":
            print("Gracias por visitar el restaurante Selerny ¡Hasta pronto!")
            break
        
        encontrado = False
        for producto in menu:
            if producto[0].strip().lower() == nombre_producto:
                encontrado = True
                precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio, descuento)
                print("\nResumen de tu compra:")
                print(f"Producto: {producto[0]}")
                print(f"Categoría: {producto[1]}")
                print(f"Precio Base: {producto[2]}")
                print(f"Precio Final con promoción: {round(precio_final, 2)}")
                opcion = input("\n¿Deseas comprar otro producto? (si/no): ").lower().strip()
                if opcion == "no":
                    print("Gracias por tu compra. ¡Disfruta tu comida!")
                    return  # salir
                else:
                    # vuelve al inicio
                    break
        
        if not encontrado:
            print("Error.... Ingresa un producto válido. Intenta nuevamente.")

mostrar_menu(menu, categoria_objetivo, umbral_precio, descuento)
comprar_producto(menu, categoria_objetivo, umbral_precio, descuento)


