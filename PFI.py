#IMPORTAMOS EL MÓDULO DE SQLITE3, CREAMOS LA CONEXIÓN CON LA BASE DE DATOS Y 
#CREAMOS LA TABLA DE PRODUCTOS
import sqlite3

conn = sqlite3.connect("inventario.db")
cursor = conn.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS stock (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio REAL NOT NULL,
    categoria TEXT NOT NULL,
    marca TEXT NOT NULL,
    vencimiento TEXT NOT NULL)"""
    )
conn.commit()

#FUNCION QUE DEVUELVE UNA TUPLA VACÍA O NO DEPENDIENDO DE SI EL NOMBRE DE PRODUCTO OTORGADO POR EL USUARIO
#YA EXISTE EN EL STOCK (NOTA: CADA VEZ QUE SE REQUIERA ENCONTRAR UN PRODUCTO EN PARTICULAR PARA
# EL PROPÓSITO QUE SEA, LE PEDIREMOS AL USUARIO QUE INGRESE EL NOMBRE DEL PRODUCTO Y NO SU ID, YA QUE
# ESTE ÚLTIMO ES UN DATO DE USO MUCHO MÁS INTERNO Y NORMALMENTE NO SE ESPERA QUE LOS USUARIOS CORRIENTES
# DEL PROGRAMA CONOZCAN CON EXACTITUD LA ID DE CADA PRODUCTO.)
def buscar_producto_existente(nombre):
    cursor.execute("SELECT * FROM stock WHERE nombre = ?", (nombre,))
    return cursor.fetchone()

#ESTA FUNCIÓN SE UTILIZA PARA TODAS LAS FUNCIONALIDADES DEL GESTOR DE INVENTARIO EN LAS CUALES SE
#PREGUNTE AL USUARIO SI DESEA CONTINUAR UTILIZANDO DICHA FUNCIONALIDAD PARA OTROS PRODUCTOS.
#EL PROPÓSITO DE ESTA FUNCIÓN ES EVITAR REPETIR EL MISMO BLOQUE DE CÓDIGO PERO CON DISTINTO MENSAJE
#POR LO QUE PARA REUTILIZAR DICHO CÓDIGO CON MENSAJES PERSONALIZADOS, TIENE EL PARÁMETRO pregunta
#EN EL CUAL SE ESCRIBE LA PREGUNTA PERSONALIZADA QUE SE HACE AL USUARIO SEGÚN LA FUNCIONALIDAD
#QUE SE ENCUENTRE UTILIZANDO
def seleccionar_opcion(pregunta):
    opcion_seleccionada = input(pregunta).upper()

    while opcion_seleccionada != "S" and opcion_seleccionada != "N":
        print("La opción ingresada no es válida.")
        opcion_seleccionada = input(pregunta).upper()
    print()

    return opcion_seleccionada

#DEFINIMOS LA FUNCIÓN DE REGISTRO DE PRODUCTOS (OPCIÓN 1)
def ingreso_nuevo_producto():
        print("HAS SELECCIONADO OPCIÓN 1: INGRESAR PRODUCTOS A INVENTARIO")
        print()

        while True:
            nombre = input("Ingrese el nombre del producto a ingresar: ").upper()

            while buscar_producto_existente(nombre):
                print(f"Ya existe un producto con el nombre {nombre}. Debe ingresar otro nombre.")
                print()
                nombre = input("Ingrese el nombre del producto a ingresar: ").upper()

            descripcion = input("Ingrese una descripción para el producto: ")

            cantidad = int(input("Ingrese la cantidad disponible en stock del producto: "))

            while cantidad <= 0:
                print("La cantidad de stock debe ser positiva.")
                print()
                cantidad = int(input("Ingrese la cantidad disponible en stock del producto: "))

            precio = float(input("Ingrese el precio del producto: "))

            categoria = input("Ingrese el rubro al que pertenece el producto: ").upper()

            marca = input("Ingrese la marca del producto: ").upper()

            vencimiento = input("Ingrese la fecha de vencimiento del producto: ").upper()

            cursor.execute("""INSERT INTO stock (nombre, descripcion, cantidad, precio, categoria, marca, vencimiento)
                           VALUES (?, ?, ?, ?, ?, ?, ?)""",
                           (nombre, descripcion, cantidad, precio, categoria, marca, vencimiento))
            conn.commit()
            
            print()
            print("PRODUCTO REGISTRADO CON ÉXITO.")
            print()

            continuar = seleccionar_opcion("¿Desea continuar ingresando nuevos productos al inventario? (S/N): ")

            if continuar == "N":
                break

#DEFINIMOS LA FUNCIÓN DE CONSULTA DE DATOS DE UN PRODUCTO (OPCIÓN 2)
def consulta_producto():
    print("HAS SELECCIONADO OPCIÓN 2: CONSULTA DE UN PRODUCTO")
    print()

    while True:
        nombre = input("Ingrese el nombre del producto cuyos datos desea consultar: ").upper()
        print()

        producto = buscar_producto_existente(nombre)
        
        if producto:
            print("-"*10 + " DATOS DEL PRODUCTO " + "-"*10)
            print()
            print(f"ID: {producto[0]}")
            print(f"NOMBRE: {producto[1]}")
            print(f"DESCRIPCIÓN: {producto[2]}")
            print(f"CANTIDAD: {producto[3]}")
            print(f"PRECIO: ${producto[4]}")
            print(f"CATEGORÍA: {producto[5]}")
            print(f"MARCA: {producto[6]}")
            print(f"VENCIMIENTO: {producto[7]}")
            print()
            print("-"*30)
        else:
            print("NO SE ENCONTRÓ UN PRODUCTO CON EL NOMBRE {nombre}.")

        print()
        
        continuar = seleccionar_opcion("¿Desea continuar consultando otros productos? (S/N): ")
                
        if continuar == "N":
            break

#DEFINIMOS LA FUNCIÓN DE LISTADO FILTRADO DE PRODUCTOS (OPCIÓN 3)
def listar_por_filtro():
    print("HAS SELECCIONADO OPCIÓN 3: LISTAR FITLRADA DE PRODUCTOS")
    print()
    print("1. Por categoría")
    print("2. Por marca")
    print()
    opcion_seleccionada = int(input("Ingrese el criterio por el que desea listar (1, 2): "))

    while opcion_seleccionada < 1 or opcion_seleccionada > 2:
        print("La opción seleccionada no es válida.")
        opcion_seleccionada = int(input("Ingrese el número de la operación que desea realizar (1, 2): "))

    print()
    if opcion_seleccionada == 1: 
        listar_por_categoria()
    else:
        listar_por_marca()
    
    print()
    input("Presione ENTER para volver al menú principal.")
    print()

#ESTA ES LA OPCIÓN 1 DE LA FUNCIÓN DE LISTADO FILTRADO DE PRODUCTOS (OPCIÓN 3), QUE MUESTRA
#ÚNICAMENTE LOS PRODUCTOS QUE PERTENEZCAN A LA CATEGORÍA SOLICITADA POR EL USUARIO
def listar_por_categoria():
    contador = 0
    categoria = input("Ingrese la categoría por la que desea buscar los productos: ").upper()
    print()

    cursor.execute("SELECT * FROM stock WHERE categoria = ?", (categoria,))
    productos = cursor.fetchall()

    if productos:
        print(f"LOS PRODUCTOS REGISTRADOS EN EL INVENTARIO PERTENECIENTES A LA CATEGORÍA {categoria} SON LOS SIGUIENTES: ")
        print()
        for i in productos:
            print("-"*10 + f" PRODUCTO {contador+1}" + "-"*10)
            print()
            print(f"ID: {i[0]}")
            print(f"NOMBRE: {i[1]}")
            print(f"DESCRIPCIÓN: {i[2]}")
            print(f"CANTIDAD: {i[3]}")
            print(f"PRECIO: ${i[4]}")
            print(f"CATEGORÍA: {i[5]}")
            print(f"MARCA: {i[6]}")
            print(f"VENCIMIENTO: {i[7]}")
            print()
            contador += 1
    else:
        print(f"NO SE ENCONTRARON PRODUCTOS PERTENECIENTES A LA CATEGORÍA {categoria}.")

#ESTA ES LA OPCIÓN 2 DE LA FUNCIÓN DE LISTADO FILTRADO DE PRODUCTOS (OPCIÓN 3), QUE MUESTRA
#ÚNICAMENTE LOS PRODUCTOS QUE PERTENEZCAN A LA MARCA SOLICIRADA POR EL USUARIO
def listar_por_marca():
    contador = 0
    marca = input("Ingrese la marca por la que desea buscar los productos: ").upper()
    print()

    cursor.execute("SELECT * FROM stock WHERE marca = ?", (marca,))
    productos = cursor.fetchall()

    if productos:
        print(f"LOS PRODUTOS REGISTRADOS EN EL INVENTARIO PERTENECIENTES A LA MARCA {marca} SON LOS SIGUIENTES: ")
        print()
        for i in productos:
            print("-"*10 + f" PRODUCTO {contador+1}" + "-"*10)
            print()
            print(f"ID: {i[0]}")
            print(f"NOMBRE: {i[1]}")
            print(f"DESCRIPCIÓN: {i[2]}")
            print(f"CANTIDAD: {i[3]}")
            print(f"PRECIO: ${i[4]}")
            print(f"CATEGORÍA: {i[5]}")
            print(f"MARCA: {i[6]}")
            print(f"VENCIMIENTO: {i[7]}")
            print()
            contador += 1
    else:
        print(f"NO SE ENCONTRARON PRODUCTOS PERTENECIENTES A LA MARCA {marca}.")
    
#ESTA ES LA FUNCIÓN DE MODIFICAR CANTIDAD EN STOCK DE UN PRODUCTO (OPCIÓN 4)
def modificar_cantidad():
    print("HAS SELECCIONADO LA OPCIÓN 4: MODIFICAR STOCK DE PRODUCTO")
    print()

    while True:
        nombre = input("Ingrese el nombre del producto cuya cantidad en stock desea modificar: ").upper()

        producto = buscar_producto_existente(nombre)
        if producto:
            nueva_cantidad = int(input(f"Ingrese la nueva cantidad a asignar al producto {nombre}"))

            while nueva_cantidad <= 0:
                print("La cantidad debe ser positiva.")
                nueva_cantidad = int(input(f"Ingrese la nueva cantidad a asignar al producto {nombre}"))
            
            cursor.execute("UPDATE stock SET cantidad = ? WHERE nombre = ?", (nueva_cantidad, nombre))
            conn.commit()
            
            print(f"SE HA ACTUALIZADO LA CANTIDAD EN STOCK DEL PRODUCTO {nombre} CON ÉXITO.")
        else:
            print(f"NO SE HA ENCONTRADO EL PRODUCTO {nombre}")
        
        print()
        continuar = seleccionar_opcion("¿Desea continuar modificando la cantidad en stock de otros productos? (S/N): ")
        
        if continuar == "N":
            break

#ESTA ES LA FUNCIÓN DE ELIMINAR UN PRODUCTO DEL INVENTARIO (OPCIÓN 5)
def eliminar_producto():
    print("HAS SELECCIONADO OPCIÓN 5: ELIMINAR PRODUCTO DE INVENTARIO")
    print()
    
    while True:
        nombre = input("Ingrese el nombre del producto que desea eliminar del inventario: ").upper()

        producto = buscar_producto_existente(nombre)

        if producto:
            cursor.execute("DELETE FROM stock WHERE nombre = ?", (nombre,))
            conn.commit()
            print(f"SE HA ELIMINADO EL PRODUCTO '{nombre}' DEL INVENTARIO CON ÉXITO.")
        else:
            print(f"NO SE HA ENCONTRADO EL PRODUCTO '{nombre}' EN EL INVENTARIO.")
        
        print()
        continuar = seleccionar_opcion("¿Desea continuar eliminando otros productos del inventario? (S/N): ")

        if continuar =="N":
            break

#ESTA ES LA FUNCIÓN DE LISTAR TODOS LOS PRODUCTOS DEL INVENTARIO (OPCIÓN 6)
def lista_productos():
    print("HAS SELECCIONADO OPCIÓN 6: MOSTRAR LISTA DE PRODUCTOS COMPLETA")
    print()

    contador = 0

    cursor.execute("SELECT * FROM stock")
    productos = cursor.fetchall()

    if productos:
        print("LOS PRODUCTOS REGISTRADOS EN EL INVENTARIO SON LOS SIGUIENTES: ")
        print()
        for i in productos:
            print("-"*10 + f" PRODUCTO {contador+1}" + "-"*10)
            print()
            print(f"ID: {i[0]}")
            print(f"NOMBRE: {i[1]}")
            print(f"DESCRIPCIÓN: {i[2]}")
            print(f"CANTIDAD: {i[3]}")
            print(f"PRECIO: ${i[4]}")
            print(f"CATEGORÍA: {i[5]}")
            print(f"MARCA: {i[6]}")
            print(f"VENCIMIENTO: {i[7]}")
            print()
            contador += 1
    else:
        print("No hay productos registrados en el inventario.")

    print()
    input("Presione ENTER para volver al menú principal.")
    print()

#ESTA ES LA FUNCIÓN DE LISTAR PRODUCTOD POR STOCK BAJO (OPCIÓN 7)
def lista_productos_stock_bajo():
    print("Has seleccionado OPCIÓN 7: LISTA DE PRODUCTOS CON STOCK BAJO")
    print()

    contador = 0

    stock_bajo = int(input("Ingrese la cantidad baja de stock: "))

    cursor.execute("SELECT * FROM stock WHERE cantidad <= ?", (stock_bajo,))
    productos = cursor.fetchall()

    if productos:
        print("LOS PRODUCTOS REGISTRADOS EN EL INVENTARIO CON BAJO STOCK SON LOS SIGUIENTES: ")
        print()
        for i in productos:
            print("-"*10 + f" PRODUCTO {contador+1} " + "-"*10)
            print()
            print(f"ID: {i[0]}")
            print(f"NOMBRE: {i[1]}")
            print(f"DESCRIPCIÓN: {i[2]}")
            print(f"CANTIDAD: {i[3]}")
            print(f"PRECIO: ${i[4]}")
            print(f"CATEGORÍA: {i[5]}")
            print(f"MARCA: {i[6]}")
            print(f"VENCIMIENTO: {i[7]}")
            print()
            contador += 1
    else:
        print("NO HAY PRODUCTOS REGISTRADOS EN EL INVENTARIO CON BAJO STOCK.")

    print()
    input("Presione ENTER para volver al menú principal.")
    print()

#ESTA ES LA FUNCIÓN DE CONSULTA DE FECHA DE VENCIMIENTO DE UN PRODUCTO (OPCIÓN 8)
def consultar_vencimiento_producto():
    print("HAS SELECCIONADO OPCIÓN 8: CONSULTAR FECHA DE VENCIMIENTO")
    print()

    while True:
        nombre = input("Ingrese el nombre del producto del cual desea conocer su fecha de vencimiento: ").upper()
        print()

        producto = buscar_producto_existente(nombre)

        if producto:
            print(f"La fecha de vencimiento del producto {nombre} es: {producto[7]}")
        else:
            print(f"No se encontró el producto {nombre} en el inventario.")

        print()
        continuar = seleccionar_opcion("¿Desea continuar consultando las fechas de vencimiento de otros productos? (S/N): ")

        if continuar == "N":
            break


#FUNCIÓN PRINCIPAL QUE MUESTRA EL MENÚ DEL GESTOR DE INVENTARIO Y SUS OPCIONES.
#AL SELECCIONAR UNA OPCIÓN, SE EJECUTA LA FUNCIÓN QUE LLEVA A CABO DICHA FUNCIONALIDAD
def main():
    while True:
        print("-"*30)
        print("MENÚ DE GESTIÓN DE PRODUCTOS")
        print("-"*30)
        print()
        print("1. Ingreso de productos nuevos a inventario")
        print("2. Consulta de datos de un producto")
        print("3. Lista filtrada de productos")
        print("4. Modificar cantidad de stock de un producto")
        print("5. Eliminar un producto de inventario")
        print("6. Lista de todos los productos")
        print("7. Lista de productos con stock bajo.")
        print("8. Consulta de fecha de vencimiento de un producto")
        print("9. Salir")
        print()

        opcion_seleccionada = int(input("Ingrese el número de la operación que desea realizar (1, 2, 3...): "))

        while opcion_seleccionada < 1 or opcion_seleccionada > 9:
            print("La opción seleccionada no es válida.")
            opcion_seleccionada = int(input("Ingrese el número de la opción que desea (1, 2, 3...): "))
        print()

        if opcion_seleccionada == 1:
            ingreso_nuevo_producto()
        elif opcion_seleccionada == 2:
            consulta_producto()
        elif opcion_seleccionada == 3:
            listar_por_filtro()
        elif opcion_seleccionada == 4:
            modificar_cantidad()
        elif opcion_seleccionada == 5:
            eliminar_producto()
        elif opcion_seleccionada == 6:
            lista_productos()
        elif opcion_seleccionada == 7:
            lista_productos_stock_bajo()
        elif opcion_seleccionada == 8:
            consultar_vencimiento_producto()
        else:
            print("CERRANDO SESIÓN...")
            break

#ESTE ES EL PROGRAMA PRINCIPAL. SE EJECUTA LA FUNCIÓN PRINCIPAL Y CUANDO EL USUARIO DECIDE
#SALIR DEL PROGRRAMA, ESTA DEJA DE EJECUTARSE Y SE CIERRA EL PROGRAMA, NO SIN ANTES
#CERRAR LA CONEXIÓN CON LA BASE DE DATOS
main()
conn.close()