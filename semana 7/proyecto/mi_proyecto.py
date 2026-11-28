
import os
import time
from datetime import date

# Aquí guardo la carpeta donde voy a trabajar con mis archivos.
CARPETA_PROYECTO = os.path.dirname(os.path.abspath(__file__))

# Estos son los archivos que voy a utilizar para guardar la información.
ARCHIVOS_BASE = [
    "ventas.txt",
    "productos.txt",
    "inventario.txt",
    "movimientos_caja.txt"
]

# Aquí tengo mi menú en forma de matriz, como se solicita en el proyecto.
MENU = [
    ["1", "Ver archivos"],
    ["2", "Leer archivo"],
    ["3", "Crear archivo"],
    ["4", "Agregar registro"],
    ["5", "Salir"]
]

# Estas variables me sirven para llevar la cuenta de las ventas.
total_dia = 0
numero_ventas = 0

# Aquí voy a guardar la fecha que escriba el usuario.
Fecha = None


def solicitar_nombre():
    """Le pido al usuario su nombre y reviso que no lo deje vacío."""
    nombre = input("\nEscribe tu nombre: ").strip()

    # Si no escribe nada, le vuelvo a pedir su nombre.
    while nombre == "":
        print("No escribiste tu nombre. Intenta otra vez.")
        nombre = input("Escribe tu nombre: ").strip()

    return nombre


def bienvenida(nombre):
    """Le doy la bienvenida al usuario usando su nombre."""
    print("\n" + "=" * 45)
    print("¡BIENVENIDO A PAPELERÍAS COLIBRÍ!")
    print("Hola,", nombre + ".")
    print("Gracias por utilizar nuestro sistema.")
    print("=" * 45)


def pantalla_carga():
    """Muestro una pequeña pantalla de carga antes de entrar al sistema."""
    print("\nCargando el sistema...")

    # Hago que aparezcan los puntos para simular que está cargando.
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.5)

    print("\n¡Listo! Ya puedes comenzar.")


def solicitar_fecha():
    """Le pido al usuario la fecha y reviso que sea una fecha válida."""
    global Fecha

    print("\nPrimero necesito registrar la fecha del día.")

    while True:
        try:
            dia = int(input("Escribe el día: "))
            mes = int(input("Escribe el mes: "))
            anio = int(input("Escribe el año: "))

            # Aquí reviso que la fecha exista en el calendario.
            date(anio, mes, dia)

            # Guardo la fecha en una tupla, como se pide en el proyecto.
            Fecha = dia, mes, anio

            print("La fecha se guardó correctamente.")
            break

        except ValueError:
            print("La fecha no es correcta. Intenta escribirla otra vez.")


def formato_fecha():
    """Convierto la fecha que guardé para poder escribirla en los archivos."""
    dia, mes, anio = Fecha
    return f"{dia:02d}/{mes:02d}/{anio}"


def normalizar(nombre):
    """Reviso el nombre del archivo y le agrego .txt si hace falta."""
    nombre = nombre.strip()

    # No permito que se escriban rutas o nombres de otras carpetas.
    if nombre == "" or os.path.basename(nombre) != nombre:
        raise ValueError("Escribe solamente el nombre del archivo.")

    # Si el usuario no escribe .txt, yo se lo agrego.
    if not nombre.lower().endswith(".txt"):
        nombre += ".txt"

    return os.path.join(CARPETA_PROYECTO, nombre)


def preparar_archivos():
    """Creo los cuatro archivos principales si todavía no existen."""
    for nombre in ARCHIVOS_BASE:
        ruta = normalizar(nombre)

        try:
            # Uso la opción a para no borrar información que ya exista.
            with open(ruta, "a", encoding="utf-8") as archivo:
                if os.path.getsize(ruta) == 0:
                    archivo.write("Registro del día: " + formato_fecha() + "\n")
                    archivo.write("-" * 35 + "\n")

        except (PermissionError, IsADirectoryError, FileNotFoundError, OSError) as error:
            print("No pude preparar el archivo", nombre)
            print("Detalles:", error)


def ver_archivos():
    """Muestro los archivos .txt que se encuentran en mi carpeta."""
    print("\n--- ARCHIVOS DISPONIBLES ---")

    try:
        archivos = [
            nombre for nombre in os.listdir(CARPETA_PROYECTO)
            if nombre.lower().endswith(".txt")
            and os.path.isfile(os.path.join(CARPETA_PROYECTO, nombre))
        ]

        if len(archivos) == 0:
            print("Todavía no hay archivos disponibles.")
        else:
            for numero, nombre in enumerate(archivos, start=1):
                print(f"{numero}. {nombre}")

    except (PermissionError, FileNotFoundError, OSError) as error:
        print("No pude mostrar los archivos.")
        print("Detalles:", error)


def leer_archivo():
    """Le pido al usuario el nombre de un archivo y muestro su contenido."""
    print("\n--- LEER ARCHIVO ---")
    nombre = input("Escribe el nombre del archivo que quieres leer: ")

    try:
        ruta = normalizar(nombre)

        # Abro el archivo en modo lectura para no cambiar su contenido.
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

        print("\nContenido del archivo:")
        print("-" * 35)

        if contenido.strip() == "":
            print("Este archivo está vacío.")
        else:
            print(contenido)

        print("-" * 35)

    except FileNotFoundError:
        print("No encontré ese archivo. Revisa el nombre.")
    except PermissionError:
        print("No tengo permiso para leer ese archivo.")
    except IsADirectoryError:
        print("Escribiste el nombre de una carpeta y no de un archivo.")
    except ValueError as error:
        print(error)
    except OSError as error:
        print("Ocurrió un problema al abrir el archivo:", error)


def crear_archivo():
    """Creo un archivo nuevo sin borrar otros archivos que ya existan."""
    print("\n--- CREAR ARCHIVO ---")
    nombre = input("¿Cómo quieres llamar a tu archivo?: ")

    try:
        ruta = normalizar(nombre)

        # Uso x para que no se reemplace un archivo que ya existe.
        with open(ruta, "x", encoding="utf-8") as archivo:
            archivo.write("Registro del día: " + formato_fecha() + "\n")
            archivo.write("-" * 35 + "\n")

        print("¡El archivo se creó correctamente!")

    except FileExistsError:
        print("Ese archivo ya existe. Escribe otro nombre.")
    except PermissionError:
        print("No tengo permiso para crear ese archivo.")
    except IsADirectoryError:
        print("Ese nombre corresponde a una carpeta.")
    except ValueError as error:
        print(error)
    except OSError as error:
        print("Ocurrió un problema al crear el archivo:", error)


def agregar_registro():
    """Agrego información a un archivo sin borrar lo que ya tenía."""
    print("\n--- AGREGAR REGISTRO ---")
    nombre = input("Escribe el nombre del archivo: ")
    contenido = input("Escribe la información que quieres guardar: ")

    try:
        ruta = normalizar(nombre)

        # Antes de guardar reviso que el archivo exista.
        if not os.path.exists(ruta):
            print("Ese archivo no existe. Primero debes crearlo.")
            return

        # Uso a para agregar información al final del archivo.
        with open(ruta, "a", encoding="utf-8") as archivo:
            archivo.write("\nFecha: " + formato_fecha() + "\n")
            archivo.write(contenido + "\n")

        print("¡La información se agregó correctamente!")

    except FileNotFoundError:
        print("No encontré el archivo.")
    except PermissionError:
        print("No tengo permiso para modificar ese archivo.")
    except IsADirectoryError:
        print("No puedes agregar información a una carpeta.")
    except ValueError as error:
        print(error)
    except OSError as error:
        print("Ocurrió un problema al guardar la información:", error)


def pedir_precio():
    """Le pido el precio al usuario y reviso que sea un número válido."""
    while True:
        try:
            precio = float(input("Escribe el precio del producto: $"))

            if precio <= 0:
                print("El precio debe ser mayor que cero.")
            else:
                return precio

        except ValueError:
            print("Escribe un precio válido usando números.")


def pedir_cantidad():
    """Le pido la cantidad de productos y reviso que sea correcta."""
    while True:
        try:
            cantidad = int(input("¿Cuántos productos se vendieron?: "))

            if cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
            else:
                return cantidad

        except ValueError:
            print("Escribe una cantidad usando números enteros.")


def registrar_venta():
    """Registro una venta y guardo sus datos en mis archivos."""
    global total_dia, numero_ventas

    print("\n--- REGISTRAR VENTA ---")

    producto = input("Nombre del producto: ").strip()

    # Reviso que el usuario escriba el nombre del producto.
    while producto == "":
        print("Necesito que escribas el nombre del producto.")
        producto = input("Nombre del producto: ").strip()

    precio = pedir_precio()
    cantidad = pedir_cantidad()

    # Calculo cuánto cuesta la cantidad de productos vendidos.
    subtotal = precio * cantidad

    # Sumo esta venta al total que llevo durante la sesión.
    nuevo_total = total_dia + subtotal
    nuevo_numero = numero_ventas + 1

    fecha_texto = formato_fecha()

    registro = (
        f"\nFecha: {fecha_texto}\n"
        f"Producto: {producto}\n"
        f"Precio: ${precio:.2f}\n"
        f"Cantidad: {cantidad}\n"
        f"Subtotal: ${subtotal:.2f}\n"
        + "-" * 35 + "\n"
    )

    try:
        # Guardo la venta en el archivo de ventas.
        with open(normalizar("ventas.txt"), "a", encoding="utf-8") as archivo:
            archivo.write(registro)

        # También guardo el movimiento del dinero.
        with open(normalizar("movimientos_caja.txt"), "a", encoding="utf-8") as archivo:
            archivo.write(
                f"\nFecha: {fecha_texto} | Entrada: ${subtotal:.2f}\n"
            )

        # Guardo la salida del producto en el inventario.
        with open(normalizar("inventario.txt"), "a", encoding="utf-8") as archivo:
            archivo.write(
                f"\nFecha: {fecha_texto} | Producto vendido: {producto} "
                f"| Cantidad: {cantidad}\n"
            )

        # Actualizo los totales después de guardar los archivos.
        total_dia = nuevo_total
        numero_ventas = nuevo_numero

        print("\n¡La venta se registró correctamente!")
        print(f"Producto: {producto}")
        print(f"Subtotal: ${subtotal:.2f}")

    except (FileNotFoundError, PermissionError, IsADirectoryError, OSError) as error:
        print("No pude guardar la venta en los archivos.")
        print("Revisa que los archivos estén disponibles.")
        print("Detalles:", error)


def consultar_resumen():
    """Muestro cuántas ventas llevo y cuánto dinero he registrado."""
    print("\n--- RESUMEN DE VENTAS ---")
    print("Fecha:", formato_fecha())
    print("Número de ventas:", numero_ventas)
    print(f"Total de ventas: ${total_dia:.2f}")
    print("-" * 35)


def submenu_registros():
    """Muestro las opciones relacionadas con las ventas y los registros."""
    while True:
        print("\n--- AGREGAR REGISTRO ---")
        print("1. Registrar una venta")
        print("2. Agregar información a un archivo")
        print("3. Consultar resumen de ventas")
        print("4. Regresar al menú principal")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            registrar_venta()
        elif opcion == "2":
            agregar_registro()
        elif opcion == "3":
            consultar_resumen()
        elif opcion == "4":
            break
        else:
            print("Esa opción no existe. Intenta otra vez.")


def inactividad():
    """Simulo diez minutos de inactividad y pregunto si quiere continuar."""
    print("\nNo seleccionaste ninguna opción.")
    print("Voy a simular el tiempo de inactividad.")

    # Uso un for para contar diez vueltas, como pide la actividad.
    for minuto in range(1, 11):
        print("Tiempo de inactividad:", minuto)
        time.sleep(0.2)

    while True:
        respuesta = input(
            "\n¿Quieres continuar usando el sistema? (si/no): "
        ).strip().lower()

        if respuesta == "si":
            print("¡Continuemos!")
            return True
        elif respuesta == "no":
            print("Regresaremos a la identificación del usuario.")
            return False
        else:
            print("Escribe si o no.")


def mostrar_menu():
    """Muestro las opciones principales que puede utilizar el usuario."""
    print("\n" + "=" * 40)
    print("       PAPELERÍAS COLIBRÍ")
    print("=" * 40)

    # Recorro mi matriz para mostrar las opciones del menú.
    for opcion in MENU:
        print(opcion[0] + ". " + opcion[1])

    print("=" * 40)


def main():
    """Inicio el programa y voy mostrando las opciones al usuario."""
    global total_dia, numero_ventas

    print("=" * 45)
    print("SISTEMA DE REGISTRO Y CÁLCULO DE VENTAS")
    print("PAPELERÍAS COLIBRÍ")
    print("=" * 45)

    # Primero le pido la fecha una sola vez.
    solicitar_fecha()

    # Preparo los archivos que voy a utilizar.
    preparar_archivos()

    # Uso este ciclo para poder volver a pedir el nombre si es necesario.
    while True:
        nombre = solicitar_nombre()
        bienvenida(nombre)
        pantalla_carga()

        # Inicio los contadores para esta sesión.
        total_dia = 0
        numero_ventas = 0

        while True:
            mostrar_menu()
            opcion = input("Selecciona una opción: ").strip()

            # Si deja la opción vacía, inicio la simulación de inactividad.
            if opcion == "":
                continuar = inactividad()

                if continuar:
                    continue
                else:
                    break

            elif opcion == "1":
                ver_archivos()

            elif opcion == "2":
                leer_archivo()

            elif opcion == "3":
                crear_archivo()

            elif opcion == "4":
                submenu_registros()

            elif opcion == "5":
                print("\nGracias por utilizar Papelerías Colibrí.")
                print("¡Que tengas un excelente día!")
                return

            else:
                print("Esa opción no es válida. Intenta otra vez.")


# Desde aquí inicio mi programa.
if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nEl programa se cerró porque se interrumpió.")

    except Exception as error:
        print("\nOcurrió un error inesperado.")
        print("El programa se cerrará para evitar otros problemas.")
        print("Detalles del error:", error)
