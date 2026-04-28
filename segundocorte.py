pelicula= {
    1: ('El conjuro', 10000, 18),
    2: ('La dama y el vagabundo', 10000, 20),
    3: ('Intelestelar', 15000, 10),
    4: ('Meteoro', 15000, 25)}

Compra= []

def Disponibles():
    print("\n--- Películas Disponibles ---")
    for pelicula_id, (titulo, precio, sillas) in pelicula.items():
        print(f"ID: {pelicula_id} | Título: {titulo} | Precio: ${precio:.2f} | Asientos: {sillas}")
    print("-----------------------------")

def seleccionar_pelicula():       
    while True: 
        try:
            Disponibles()
            pelicula_id = int(input("Seleccione el ID de la película (o 0 para salir): "))
            if pelicula_id == 0:
                return None
            if pelicula_id in pelicula:
                return pelicula_id
            else:
                print("Error: ID de película no válido. Intente de nuevo.")
        except ValueError:
            print("Error: Entrada no numérica. Por favor, ingrese un número.") 

def Seleccionar_cantidad(pelicula_id):
    titulo, precio, asientos_disponibles = pelicula[pelicula_id]
    while True:
        try:
            Cantidad = int(input(f"Ingrese la cantidad de boletas para '{titulo}' (disponibles: {asientos_disponibles}): "))
            if Cantidad <= 0:
                print("Error: La cantidad debe ser mayor que cero.")
            elif Cantidad > asientos_disponibles:
                print(f"Error: Solo hay {asientos_disponibles} asientos disponibles para esta película.")
            else:
                return Cantidad
        except ValueError:
            print("Error: Entrada no numérica. Por favor, ingrese un número.")

def process_purchase(pelicula_id, Cantidad):
    titulo, precio, asientos_disponibles = pelicula[pelicula_id]
    total_precio = precio * Cantidad

    print(f"\n--- Confirmación de Compra ---")  
    print(f"Película: {titulo}")
    print(f"Cantidad: {Cantidad} boleta(s)")
    print(f"Total a pagar: ${total_precio:.2f}")

    confirm = input("Confirmar compra (s/n): ").lower()
    if confirm == 's':
        pelicula[pelicula_id] = (titulo, precio, asientos_disponibles - Cantidad)
        
        purchase_record = {
            'pelicula_id': pelicula_id,
            'titulo': titulo,
            'Cantidad': Cantidad,
            'total_precio': total_precio}
        Compra.append(purchase_record)
        print("¡Compra realizada con éxito!\n")
    else:
        print("Compra cancelada.\n")

def menu():
    print("¡Bienvenido al sistema de compra de boletas de cine!")
    while True:
        pelicula_id = seleccionar_pelicula()
        if pelicula_id is None:
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break
        
        Cantidad = Seleccionar_cantidad(pelicula_id)
        if Cantidad is not None:
            process_purchase(pelicula_id, Cantidad)

menu()
if Compra:
    print("\n--- Historial de Compras ---")
    for p in Compra:
        print(f"Película: {p['titulo']}, Cantidad: {p['Cantidad']}, Total: ${p['total_precio']:.2f}")
else:
    print("No se realizaron compras.")

