juegos = {
    'G001' : ['Eclipse Runner', 'PC', 'accion','T', True, 'NovaStudio'],
    'G002' : ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003' : ['Sky Legends', 'PS5', 'aventura','T', True, 'OrionGames'],
    'G004' : ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005' : ['Mystic Farm', 'Switch', 'simulacion','E', False, 'GreenSeed'],
    'G006' : ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}
     
def validacion_codigo(codigo):
    if codigo != "":
        return True
    return False

def validacion_titulo(titulo):
    if titulo.strip():
        return True
    return False

def validacion_plataforma(plataforma):
    if plataforma.strip() !="":
        return True
    return False

def validacion_genero(genero):
    if genero !="":
        return True
    return False

def validacion_clasificacion(clasificacion):
    if clasificacion.strip()==['E','T','M']:
        return True
    return False

def validacion_multiplayer(multiplayer):
    if multiplayer.strip().lower()== 's':
        return True
    return False
    
def validacion_editor(editor):
    if editor.strip() != "":
        return True
    return False

def validacion_precio(precio):
    if precio > 0:
        return True
    return False

def validacion_stock(stock):
    if stock >= 0:
        return True
    return False

def stock_plataforma(plataforma):
    total=0
    plataforma_buscada=plataforma.strip()

    for codigo,datos in juegos.items():
        if datos[1].lower() == plataforma_buscada:
            total += inventario[codigo][1]
    print(f"El total de stock disponibles es : {total}")

def busqueda_precios(p_min, p_max):
    
    resultados=[]

    for codigo, datos_operativos in inventario.items():
        precio = datos_operativos[0]
        unidades = datos_operativos[1]
        
        if p_min <= precio <= p_max and unidades != 0:
            titulo = juegos[codigo][0]
            resultados.append(f"{titulo}--{codigo}")
            
    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")

def actualizar_precio(codigo, nuevo_precio):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio not in inventario:
        return False
    inventario[codigo_limpio][0] = nuevo_precio
    return True

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio in juegos:
        return False
        
    juegos[codigo_limpio] = [titulo, plataforma, genero, clasificacion.upper(), multiplayer, editor]
    inventario[codigo_limpio] = [precio, stock]
    return True

def eliminar_juego(codigo):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio not in juegos:
        return False
        
    del juegos[codigo_limpio]
    del inventario[codigo_limpio]
    return True


while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    
    opcion_menu = input("Ingrese opción: ").strip()
    
    if opcion_menu == '1':
        plataforma = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma)

    elif opcion_menu == '2':
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
            
            if p_min >= 0 and p_max >= p_min:
                busqueda_precios(p_min, p_max)
            else:
                print("Los rangos ingresados no son lógicos.")
        except ValueError:
            print("Debe ingresar valores enteros")
            
    elif opcion_menu == '3':
        continuar = 's'
        while continuar.lower() == 's':
            codigo = input("Ingrese código del juego: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if validacion_precio(nuevo_precio):
                    exito = actualizar_precio(codigo, nuevo_precio)
                    if exito:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero mayor que cero.")
            except ValueError:
                print("Debe ingresar valores enteros")
                
            continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            
    elif opcion_menu == '4':
        codigo = input("Ingrese código del arreglo: ").strip().upper()
        if not validacion_codigo(codigo):
            print("Error: El código no puede estar vacío.")
            continue
            
        titulo = input("Ingrese titulo: ").strip()
        if not validacion_titulo(titulo):
            print("Error: El titulo no puede estar vacío.")
            continue
            
        plataforma = input("Ingrese plataforma: ").strip()
        if not validacion_plataforma(plataforma):
            print("Error: La plataforma no puede estar vacía.")
            continue
            
        genero = input("Ingrese el genero: ").strip()
        if not validacion_genero(genero):
            print("Error: El genero no puede estar vacío.")
            continue
            
        clasificacion = input("Ingrese clasificacion (E/T/M): ").strip().upper()
        if not validacion_clasificacion(clasificacion):
            print("Error: La clasificacion debe ser E, T o M.")
            continue
            
        multiplayer = input("¿Es multiplayer? (s/n): ").strip().lower()
        if not validacion_multiplayer(multiplayer):
            print("Error: Debe ingresar 's' o 'n'.")
            continue
        
        editor = input("Ingrese editor: ").strip()
        if not validacion_editor(editor):
            print("Error: El editor no puede estar vacío.")
            continue
            
        try:
            precio = int(input("Ingrese precio: "))
            if not validacion_precio(precio):
                print("Error: El precio debe ser un número mayor a cero.")
                continue
                
            stock = int(input("Ingrese stock: "))
            if not validacion_stock(stock):
                print("Error: EL stock deben ser cero o mayor.")
                continue
                
            exito = agregar_juego(codigo, titulo, plataforma , genero, clasificacion, multiplayer, editor, precio, stock)
            if exito:
                print("juego agregado")
            else:
                print("El código ya existe")
                
        except ValueError:
            print("Error: Precio y stock deben ser valores enteros.")
            
    elif opcion_menu == '5':
        codigo = input("Ingrese código del arreglo a eliminar: ")
        exito = eliminar_juego(codigo)
        if exito:
            print("Juego eliminado")
        else:
            print("El código no existe")
            
    elif opcion_menu == '6':
        print("Programa finalizado.")
        break
        
    else:
        print("Debe seleccionar una opción válida")                  

