def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    else:
        return True
def validar_categoria(categoria):
    if categoria.strip() == "":
        return False
    else:
        return True
def validar_subcategoria(subcategoria):
    if subcategoria.strip() == "":
        return False
    else:
        return True
def validar_marca(marca):
    if marca.strip() == "":
        return False
    else:
        return True
def validar_pais(pais):
    if pais.strip() == "":
        return False
    else:
        return True
def validar_es_electrica(es_electrica):
    if es_electrica == "s":
        return True
    else:
        return False
def validar_precio(precio_minimo,precio_maximo):
    if precio_minimo <= precio_maximo:
        return True
    else:
        return False
def validar_unidades(unidades):
    if unidades > 0:
        return True
    else:
        return False
def validar_codigoherramienta(codigo_herramienta):
    if codigo_herramienta.strip() == "":
        return False
    else:
        return True
def validar_precionuevo(precionuevo):
    if precionuevo > 0:
        return True
    else:
        return False
def buscar_por_codigo(herramientas,codigo):
    for codigo in herramientas:
        if herramientas["Codigo herramienta"] == codigo:
            return True
        else:
            return False
def mostrar_menu():
    print("===== MENU PRINCIPAL ======")
    print("1.- Unidades por categoría")
    print("2.- Busqueda de herramientas por rango de precio")
    print("3.- Actualizar precio de herramienta")
    print("4.- Agregar herramienta")
    print("5.- Eliminar herramienta")
    print("6.- Salir")
    print("=================================")
def leer_op(opcion):
    try:
        opcion = int(input("Escoja del 1 al 6 porfavor: "))
        while opcion < 1 or opcion > 6:
            print("Error, ingresa una opción válida....")
            opcion = int(input("Escoja del 1 al 6 porfavor: "))
    except ValueError:
        print("Error, el valor o los valores ingresados no son válidos....")
def unidades_por_categoria(herramientas):
    herramientas = []
    if len(herramientas) == 0:
        print("Error, no se ha encontrado herramientas....")
        return
    else:
        for herramienta in herramientas:
            print(herramientas)
def busqueda_herramienta_por_rangodeprecio(herramientas,bodega, precio_minimo,precio_maximo):
    try:
        bodega = []
        precio_minimo = int(input("Precio minimo: "))
        precio_maximo = int(input("Precio maximo: "))
        while not validar_precio(precio_minimo,precio_maximo):
            print("Error, el precio minimo debe ser mayor o igual a cero y menor o igual que el precio maximo")
            precio_minimo = int(input("Precio minimo: "))
            precio_maximo = int(input("Precio maximo: "))
            precio_final = precio_minimo <= precio_maximo
        for producto in len(bodega):
            if producto["Precio"] == precio_final:
                print(f"Se ha encontrado el producto: {producto["Precio"]}")
                return
            else:
                print("Producto no encontrado....")
    except ValueError:
        print("Error,ingrese valores enteros válidos.....")
def actualizar_precioherramienta(bodega,codigo_herramienta,precionuevo):
    while True:
        for i in range(len(bodega)):
            if bodega[i]["Codigo de la herramienta"] == codigo_herramienta:
                precionuevo = int(input("Nuevo precio de la herramienta($): "))
                while not validar_precionuevo(precionuevo):
                    print("Error, ingrese un valor válido....")
            else:
                print("No existe el código, asi que el precio no puede ser actualizable....")
                pregunta = input("¿Desea actualizar otro precio (s/n): ").lower()
                if pregunta == "s":
                    print("Se sigue actualizando precios....")
                    continue
                else:
                    break
def agregar_herramienta(herramientas,bodega):
    bodega = []
    herramientas = []
    codigo_herramienta = input("Codigo herramienta: ").upper()
    while not validar_codigoherramienta(codigo_herramienta):
        print("Error, intente nuevamente....")
        codigo_herramienta = input("Codigo herramienta: ").upper()
    nombre = input("Nombre de la herramienta: ").strip()
    while not validar_nombre(nombre):
        print("Error intente nuevamente....")
        nombre = input("Nombre de la herramienta: ").strip()
    categoria = input("Categoria (Electrica,manual o medición): ").strip()
    while not validar_categoria(categoria):
        print("Error, intente nuevamente....")
        categoria = input("Categoria (Electrica,manual o medición): ").strip()
    subcategoria = input("Subcategoria: ").strip()
    while not validar_subcategoria(subcategoria):
        print("Error, intente nuevamente....")
        subcategoria = input("Subcategoria: ").strip()
    marca = input("Marca: ").strip()
    while not validar_marca(marca):
        print("Error, intente nuevamente...")
        marca = input("Marca: ").strip()
    pais = input("Pais de origen: ").strip()
    while not validar_pais(pais):
        print("Error, intente nuevamente.....")
        pais = input("Pais de origen: ").strip()
    es_electrica = input("¿Es electrica? (s/n): ").lower()
    while not validar_es_electrica(es_electrica):
        print("Error, intente nuevamente....")
        es_electrica = input("¿Es electrica? (s/n): ").lower()
    precio = int(input("Precio: "))
    while not validar_precio(precio):
        print("Error, ingrese un precio correcto....")
        precio = int(input("Precio: "))
    unidades = int(input("Unidades: "))
    while not validar_unidades(unidades):
        print("Error, ingrese un numero correcto.")
        unidades = int(input("Unidades: "))
    herramienta = {
        "Codigo herramienta": codigo_herramienta,
        "Nombre": nombre,
        "Categoria": categoria,
        "Subcategoria": subcategoria,
        "Marca": marca,
        "Pais": pais,
        "¿Es electrica? (s/n)": es_electrica,
        "Precio": precio,
        "Unidades": unidades
    }
    herramientas.append(herramienta)
    bodega.append(herramienta)
def eliminar_herramienta(herramientas,bodega,codigo):
    herramientas = []
    bodega = []
    for i in range(len(herramientas)):
        if herramientas[i]["Codigo herramienta"] == codigo:
            print("Herramienta eliminada con éxito de 'herramientas'")
            herramientas.pop(i)
            return
        else:
            print("El código no existe....")
    for i in range(len(bodega)):
        if bodega[i]["Codigo herramienta"] == codigo:
            print("Herramienta eliminada con éxito de 'bodega'")
            bodega.pop(i)
            return
        else:
            print("El código no existe en la bodega....")

herramientas = []
bodega = []
opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_op(opcion)
    match opcion:
        case 1:
            unidades_por_categoria(herramientas)
        case 2:
            precio_minimo = int(input("Precio minimo: "))
            precio_maximo = int(input("Precio maximo: "))
            while not validar_precio(precio_minimo,precio_maximo):
                print("Error, intente nuevamente....")
            precio_minimo = int(input("Precio minimo: "))
            precio_maximo = int(input("Precio maximo: "))
            posicion = busqueda_herramienta_por_rangodeprecio(herramientas,precio_minimo,precio_maximo)
            if posicion != -1:
                print(f"Herramienta encontrada en la lista de herramientas: {herramientas} y en bodega: {bodega}")
            else:
                print("No se ha encontrado alguna herramienta, ya sea en la lista de herramientas o en bodega....")
        case 3:
            actualizar_precioherramienta(bodega,codigo_herramienta,precionuevo)
        case 4:
            agregar_herramienta(herramientas)
        case 5:
            eliminar_herramienta(herramientas,bodega,codigo)
        case 6:
            salir = input("Desea salir del programa? (s/n): ").lower()
            if salir == "s":
                print("Saliendo.....")
                break
            else:
                print("Continuando con los registros....")
                continue
        case _:
            print("Opción inválida.....")
