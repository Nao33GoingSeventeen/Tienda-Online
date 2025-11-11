##Arreglo productos
productos = ["laptop", "mouse", "teclado", "audífonos", "monitor"]
##lista para precios
precios = [2500, 50, 120, 80, 300]

##Arreglo para el carrito
carrito=[]

##Funcion para mostrar los productos
def mostrarProductos():
    for i in range(len(productos)):
        print(f"{i+1}. {productos[i]} - ${precios[i]}")
        
##Función para agregar el producto al carrito
def agregarAlCarrito():
    print("\n--- PRODUCTOS DISPONIBLES ---")
    mostrarProductos()
    
    opcion = int(input("Digite el número del producto que va a comprar: \n--> ")) - 1

    ##Verificar la opción
    if opcion >= 0 and opcion <= len(productos):
        ## Agregar precio del producto al carrito
        carrito.append(precios[opcion])
        print(f"{productos[opcion]} agregado al carrito ")
    
    else:
        print("Opción inválida")

## Función mostrar Total
def mostrarTotal():
    if len(carrito) == 0:
        print("Carrito vacío ")
    
    else: 
        total = sum(carrito)
        print(f"Total a pagar ${total}")  


## Función para mostrar el menú
def menu():
    while True:
        print("\n---- TIENDA ONLINE TECH ---- ")
        print("1. VER PRODUCTO") 
        print("2. AGREGAR PRODUCTO AL CARRITO") 
        print("3. VER EL TOTAL A PAGAR") 
        print("4. SALIR") 
        
        opcion = int(input("Digite una opción: \n--> "))
        
        ## if-elif dependiendo de la opción
        if opcion == 1:
            mostrarProductos()
        elif opcion == 2:
            agregarAlCarrito()
        elif opcion == 3:
            mostrarTotal()
        elif opcion == 4:    
            print("Hasta la próxima...\n")
            break
        else:
            print("Opción inválida")

menu()            