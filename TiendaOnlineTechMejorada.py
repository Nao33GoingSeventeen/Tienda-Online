##Arreglo productos
productos = ["laptop", "mouse", "teclado", "audífonos", "monitor"]
##lista para precios
precios = [2500, 50, 120, 80, 300]

##Arreglo para el carrito
carrito=[]

##Funcion para mostrar los productos
def mostrarProductos():
    for i in range(len(productos)):
        print(f"{i+1}. {productos[i]} - ${precios[i]:.1f}")

##Función para agregar productos al inventario
def agregarProductosAlInventario():
    ## Variable para poder salir del bucle y de la función
    salir = False
    nuevoProducto = input("\nIngrese el nombre del nuevo producto: \n--> ")    
    for i in range(len(productos)):
        ## Verificar que el nombre del producto aún no exista
        if nuevoProducto == productos[i]:
            print("\nYa existe un producto con el mismo nombre")
            ## Salir de bucle
            salir = True
            break
        
    while not salir:
        ## Agregar precio al producto        
        precioProducto = input("Ingrese el precio del nuevo producto: \n--> ")
        try:
            precioProductoNuevo = float(precioProducto)
            ##Si el usuario ingresa un precio negativo
            if precioProductoNuevo < 0:
                print("\nPor favor ingrese un precio de producto válido")
                continue
            else:
                ## Agregar producto al inventario
                productos.append(nuevoProducto)
                ## Agregar el precio al arreglo de precios
                precios.append(precioProductoNuevo)
                print("\n¡Producto agregado con éxito!")
                salir = True
        ## El usuario ingresó un valor de precio no numérico    
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue
            
                
##Función para eliminar productos del inventario
def eliminarProductoInventario():
    print("\n--- PRODUCTOS DISPONIBLES ---")
    mostrarProductos()
    
    while True:
        opcion = input("\nDigite el número del producto a eliminar: \n--> ") 
        try:
            numeroProducto = int(opcion) -1
            ##Verificar que el producto exista
            if numeroProducto >= 0 and numeroProducto < len(productos):
                ##Eliminar producto del inventario
                productos.pop(numeroProducto)
                print("\n¡Producto eliminado con éxito!")
                break
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue

##Función para actualizar los productos del inventario
def actualizarProductoInventario():
    print("\n--- PRODUCTOS DISPONIBLES ---")
    mostrarProductos()
   ## Bucle para el número del producto a actualizar 
    while True:
        opcion = input("\nDigite el número del producto a actualizar: \n--> ") 
        try:
            numeroProducto = int(opcion) -1
            ##Verificar que el producto exista
            if numeroProducto >= 0 and numeroProducto < len(productos):
                productoActualizado = input("\nIngrese el nuevo nombre del producto: \n-->")
                break
        ## No se ingresaron valores numéricos    
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue
        
    salir = False  
    for i in range(len(productos)):
        ## Verificar que el nombre del producto aún no exista
        if productoActualizado == productos[i]:
            print("\nYa existe un producto con el mismo nombre")
            ## Salir de bucle
            salir = True
            break
        
    while not salir:
        ## Agregar precio al producto        
        precioProducto = input("Ingrese el nuevo precio del producto: \n--> ")
        try:
            precioNuevo = float(precioProducto)
            ##Si el usuario ingresa un precio negativo
            if precioNuevo < 0:
                print("\nPor favor ingrese un precio de producto válido")
                continue
            else:
                ## Actualizar el producto del inventario
                productos[numeroProducto] = productoActualizado
                ## Agregar el precio al arreglo de precios
                precios[numeroProducto] = precioNuevo
                print("\n¡Producto actualizado con éxito!")
                salir = True
        ## El usuario ingresó un valor de precio no numérico    
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue
        
            
##Función para agregar el producto al carrito
def agregarAlCarrito():
    print("\n--- PRODUCTOS DISPONIBLES ---")
    mostrarProductos()
    
    while True:
        opcion = input("\nDigite el número del producto que va a comprar: \n--> ")
        try:
            opcionCarrito = int(opcion)-1
            ##Verificar la opción
            if opcionCarrito >= 0 and opcionCarrito < len(productos):
                ## Agregar el producto al carrito
                carrito.append(opcionCarrito)
                print(f"{productos[opcionCarrito]} agregado al carrito ")
                break
            else:
                print("Opción inválida")
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue
        

## Función mostrar el total a pagar
def mostrarTotal():
        total = sum(precios[i] for i in carrito)
        print("------------------------------")
        print(f"TOTAL A PAGAR: ${total:.1f}")

## Función para mostrar los productos que hay en el carrito  
def mostrarProductosCarrito():
    if len(carrito) == 0:
        print("\nCarrito vacío ")
    
    else: 
        ##Mostrar cada uno de los productos del carrito
        for i in range(len(carrito)):
            print(f"{i+1}. {productos[carrito[i]]} - ${precios[carrito[i]]:.1f}")
        
        ##Mostrar el total a pagar de los productos
        mostrarTotal()
        
##Eliminar productos del carrito
def eliminarDelCarrito():
    print("\n--- PRODUCTOS DEL CARRITO ---")
    mostrarProductosCarrito()
    
    while True:
        opcion = input("\nDigite el número del producto a eliminar: \n--> ") 
        try:
            numeroProducto = int(opcion) -1
            ##Verificar que el producto exista
            if numeroProducto >= 0 and numeroProducto < len(carrito):
                ##Eliminar producto del inventario
                carrito.pop(numeroProducto)
                print("\n¡Producto eliminado del carrito con éxito!")
                break
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue    

## Función para mostrar el menú
def menu():
    while True:
        print("\n---- TIENDA ONLINE TECH ---- ")
        print("\n1. VER PRODUCTOS") 
        print("2. AGREGAR PRODUCTOS AL INVENTARIO") 
        print("3. ELIMINAR PRODUCTOS DEL INVENTARIO") 
        print("4. ACTUALIZAR PRODUCTOS DEL INVENTARIO") 
        print("5. VER PRODUCTOS DEL CARRITO-COMPRAR") 
        print("6. AGREGAR PRODUCTO AL CARRITO-COMPRAR") 
        print("7. ELIMINAR PRODUCTO DEL CARRITO") 
        print("8. SALIR") 
        
        opcionMenu = input("\nDigite una opción: \n--> ")
        try: 
            opcion = int(opcionMenu) 
            ## if-elif dependiendo de la opción
            if opcion == 1:
                mostrarProductos()
            elif opcion == 2:
                agregarProductosAlInventario() 
            elif opcion == 3:
                eliminarProductoInventario()  
            elif opcion == 4:
                actualizarProductoInventario()
            elif opcion == 5: 
                mostrarProductosCarrito()
            elif opcion == 6:
                agregarAlCarrito()
            elif opcion == 7:
                eliminarDelCarrito()
            elif opcion == 8:    
                print("Hasta la próxima...\n")
                break
            else:
                print("\nOpción inválida")
                continue
        ## El usuario no ingresa valores numéricos    
        except ValueError:
            print("\n--- ERROR ---")
            print("Por favor ingrese valores numéricos")
            continue
        

menu()            