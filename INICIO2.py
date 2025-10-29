import sys
admin_usuario = "Admin"
admin_contraseña = "Clave123"

usuarios = ["usuario1", "usuario2"]
contraseñas = ["pass1", "pass2"]

productos = []

def agregar_productos_usuario():
    print("\nAgregar 3 productos:")
    i = 0
    while i < 3:
        nombre = input(f"Nombre producto {i+1}: ")
        precio = float(input(f"Precio producto {i+1}: "))
        marca = input(f"Marca producto {i+1}: ")
        producto = {"nombre": nombre, "precio": precio, "marca": marca}
        productos.append(producto)
        i = i + 1
    print("Productos agregados.\n")

def venta_usuario():
    if len(productos) < 3:
        print("Debe agregar los productos primero (opción 1).")
        return
    total = 0
    print("\nProductos en venta:")
    i = 0
    while i < len(productos):
        p = productos[i]
        print(f"{p['nombre']} - Marca: {p['marca']} - Precio: ${p['precio']:.2f}")
        total = total + p['precio']
        i = i + 1
    print(f"Total a pagar: ${total:.2f}\n")

def factura_usuario():
    if len(productos) < 3:
        print("Debe agregar los productos primero (opción 1).")
        return
    print("\nDatos para factura:")
    cliente = input("Nombre del cliente: ")
    direccion = input("Dirección: ")
    telefono = input("Teléfono: ")

    total = 0
    i = 0
    print("\n----- FACTURA -----")
    print(f"Cliente: {cliente}")
    print(f"Dirección: {direccion}")
    print(f"Teléfono: {telefono}")
    print("Productos:")
    while i < len(productos):
        p = productos[i]
        print(f"- {p['nombre']} ({p['marca']}): ${p['precio']:.2f}")
        total = total + p['precio']
        i = i + 1
    print(f"Total a pagar: ${total:.2f}")
    print("-------------------\n")

def menu_usuario():
    print("Menu Usuario:")
    print("1. Agregar Productos")
    print("2. Venta")
    print("3. Factura")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_productos_usuario()
    if opcion == "2":
        venta_usuario()
    if opcion == "3":
        factura_usuario()
    if opcion == "4":
        print("Saliendo...")
        sys.exit(0)

def admin_agregar_usuario():
    nuevo_usuario = input("Ingrese nuevo nombre de usuario a agregar: ")
    usuarios.append(nuevo_usuario)
    print("Usuario agregado:", nuevo_usuario)

def admin_modificar_contraseña():
    usuario_mod = input("Ingrese el nombre de usuario para modificar contraseña: ")
    i = 0
    encontrado = False
    while i < len(usuarios):
        if usuarios[i] == usuario_mod:
            nueva_contra = input("Ingrese la nueva contraseña: ")
            contraseñas[i] = nueva_contra
            print("Contraseña modificada para:", usuario_mod)
            encontrado = True
        i = i + 1
    if not encontrado:
        print("Usuario no encontrado")

def admin_agregar_producto():
    nombre_producto = input("Ingrese nombre del producto a agregar: ")
    precio_producto = float(input("Ingrese precio del producto: "))
    marca_producto = input("Ingrese marca del producto: ")
    producto = {"nombre": nombre_producto, "precio": precio_producto, "marca": marca_producto}
    productos.append(producto)
    print("Producto agregado:", nombre_producto)

def menu_admin():
    print("Menu Administrador:")
    print("1. Agregar nuevo usuario")
    print("2. Modificar contraseñas")
    print("3. Agregar productos")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        admin_agregar_usuario()
    if opcion == "2":
        admin_modificar_contraseña()
    if opcion == "3":
        admin_agregar_producto()
    if opcion == "4":
        print("Saliendo...")
        sys.exit(0)


print("Ingrese como:")
print("1. Usuario")
print("2. Administrador")

tipo = input("Seleccione opción: ")

if tipo == "1":
    usuario = input("Usuario: ")
    contraseña = input("Contraseña: ")

    i = 0
    acceso = False
    while i < len(usuarios):
        if usuarios[i] == usuario:
            if contraseñas[i] == contraseña:
                acceso = True
           
        i = i + 1

    if acceso == True:
        print("Acceso correcto. Bienvenido usuario", usuario)
        menu_usuario()
    if acceso == False:
        print("vuelva a intentar")

if tipo == "2":
    usuario = input("Usuario administrador: ")
    contraseña = input("Contraseña administrador: ")

    if usuario == admin_usuario:
        if contraseña == admin_contraseña:
            print("Acceso correcto. Bienvenido administrador", usuario)
            menu_admin()
        if contraseña != admin_contraseña:
            print("vuelva a intentar")
    if usuario != admin_usuario:
        print("vuelva a intentar")
