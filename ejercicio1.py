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
    if es_electrica == "s" or es_electrica == "n":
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
    for i in range(len(herramientas)):
        if herramientas[i]["Codigo herramienta"] == codigo:
            return i
    return -1
    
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
    while True:
        try:
            opcion = int(input("Escoja del 1 al 6 porfavor: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Error,ingrese una opción válida")
        except ValueError:
            print("Error, ingrese un valor entero válido....")
def unidades_por_categoria(herramientas):
    if len(herramientas) == 0:
        print("Error, no se ha encontrado herramientas....")
        return
    else:
        categorias = []
        for herramienta in herramientas:
            categoria = herramienta["Categoria"]
            if categoria not in categorias:
                total_unidades = 0
                for producto in herramientas:
                        if producto["Categoria"].lower() == categoria.lower():
                            total_unidades += producto["Unidades"]
                        print(f"Categoria: {categoria}")
                        print(f"Unidades: {total_unidades}")
                        print("=================================================")
                        categorias.append(categoria)
def busqueda_herramienta_por_rangodeprecio(herramientas,bodega, precio_minimo,precio_maximo):
    encontrados = 0
    if len(herramientas) == 0:
        print("No existen herramientas registradas.....")
        return
    else:
        for producto in herramientas:
            if producto["Precio"] >= precio_minimo and producto["Precio"] <= precio_maximo:
                print("Herramienta encontrada.....")
                print(f"Codigo: {producto['Codigo herramienta']}")
                print(f"Nombre: {producto['Nombre']}")
                print(f"Categoria: {producto['Categoria']}")
                print(f"Precio: ${producto['Precio']}")
                print(f"Unidades: {producto['Unidades']}")
                print("=======================================")
                encontrados += 1
        if encontrados == 0:
                    print("Producto no encontrado.....")
def actualizar_precioherramienta(bodega,codigo_herramienta,precionuevo):
    posicion = buscar_por_codigo(bodega,codigo_herramienta)
    if posicion != -1:
        while not validar_precionuevo(precionuevo):
            print("Error, ingrese un valor válido.....")
            try:
                precionuevo = int(input("Nuevo precio de la herramienta: "))
            except ValueError:
                precionuevo = 0
        bodega[posicion]["Precio"] = precionuevo
        print("Precio actualizado correctamente....")
    else:
        print("No existe el código, asi que el precio no puede ser actualizado.....")
def agregar_herramienta(herramientas,bodega):
    codigo_herramienta = input("Codigo herramienta: ").upper()
    while not validar_codigoherramienta(codigo_herramienta):
        print("Error, intente nuevamente....")
        codigo_herramienta = input("Codigo herramienta: ").upper()
    while buscar_por_codigo(herramientas,codigo_herramienta) != -1:
        print("Error, el codigo ya existe....")
        codigo_herramienta = input("Codigo herramienta: ").upper()
    while not validar_codigoherramienta(codigo_herramienta):
        print("Error, intente nuevamente.....")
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
    posicion = buscar_por_codigo(herramientas,codigo)
    if posicion != -1:
        herramientas.pop(posicion)
        posicion_bodega = buscar_por_codigo(bodega,codigo)
        if posicion_bodega != -1:
            bodega.pop(posicion_bodega)
            print("Herramienta eliminada con éxito")
        else:
            print("El código no existe......")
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
            try:
                precio_minimo = int(input("Precio minimo: "))
                precio_maximo = int(input("Precio maximo: "))
                while not validar_precio(precio_minimo,precio_maximo):
                    print("Error, intente nuevamente....")
                    precio_minimo = int(input("Precio minimo: "))
                    precio_maximo = int(input("Precio maximo: "))
                busqueda_herramienta_por_rangodeprecio(herramientas,bodega,precio_minimo,precio_maximo)
            except ValueError:
                print("Error, ingrese valores enteros válidos.....")
        case 3:
            codigo_herramienta = input("Codigo herramienta: ").strip().upper()
            try:
                precionuevo = int(input("Nuevo precio: "))
                actualizar_precioherramienta(bodega,codigo_herramienta, precionuevo)
            except ValueError:
                print("Error,ingrese un nuevo precio válido....")
        case 4:
            agregar_herramienta(herramientas,bodega)
        case 5:
            codigo = input("Codigo herramienta: ").strip().upper()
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
