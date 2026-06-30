import json
import csv

ARCHIVO = "productos.json"

def cargar_productos():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

def guardar_productos(productos):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(productos, archivo, indent=4, ensure_ascii=False)

def listar(productos):
    if not productos:
        print("No hay productos")
        return

    for p in productos:
        print("-" * 40)
        print(f"ID: {p['id']}")
        print(f"Nombre: {p['nombre']}")
        print(f"Categoria: {p['categoria']}")
        print(f"Precio: {p['precio']}")
        print(f"Stock: {p['stock']}")

def agregar(productos):
    try:
        id = int(input("ID: "))

        for p in productos:
            if p["id"] == id:
                print("Ese ID ya existe")
                return

        nombre = input("Nombre: ").strip()
        if nombre == "":
            print("Nombre inválido")
            return

        categoria = input("Categoria: ").strip()

        precio = float(input("Precio: "))
        if precio <= 0:
            print("Precio inválido")
            return

        stock = int(input("Stock: "))
        if stock < 0:
            print("Stock inválido")
            return

        productos.append({
            "id": id,
            "nombre": nombre,
            "categoria": categoria,
            "precio": precio,
            "stock": stock
        })

        print("Producto agregado")

    except ValueError:
        print("Dato inválido")

def buscar(productos):
    nombre = input("Nombre a buscar: ").lower()

    encontrado = False

    for p in productos:
        if nombre in p["nombre"].lower():
            print(p)
            encontrado = True

    if not encontrado:
        print("No encontrado")

def modificar(productos):
    try:
        id = int(input("ID: "))

        for p in productos:
            if p["id"] == id:
                nuevo = int(input("Nuevo stock: "))

                if nuevo < 0:
                    print("Stock inválido")
                    return

                p["stock"] = nuevo
                print("Stock actualizado")
                return

        print("Producto inexistente")

    except ValueError:
        print("Dato inválido")

def eliminar(productos):
    try:
        id = int(input("ID: "))

        for p in productos:
            if p["id"] == id:
                productos.remove(p)
                print("Producto eliminado")
                return

        print("Producto inexistente")

    except ValueError:
        print("Dato inválido")

def categoria(productos):
    cat = input("Categoria: ").lower()

    existe = False

    for p in productos:
        if p["categoria"].lower() == cat:
            print(p)
            existe = True

    if not existe:
        print("No hay productos")

def estadisticas(productos):
    if not productos:
        print("Sin datos")
        return

    print("Cantidad de productos:", len(productos))

    total_stock = sum(p["stock"] for p in productos)
    print("Stock total:", total_stock)

    promedio = sum(p["precio"] for p in productos) / len(productos)
    print("Precio promedio:", round(promedio, 2))

    caro = max(productos, key=lambda x: x["precio"])
    barato = min(productos, key=lambda x: x["precio"])

    print("Más caro:", caro["nombre"], "$", caro["precio"])
    print("Más barato:", barato["nombre"], "$", barato["precio"])

    categorias = {}

    for p in productos:
        if p["categoria"] in categorias:
            categorias[p["categoria"]] += 1
        else:
            categorias[p["categoria"]] = 1

    print("Productos por categoría")

    for c, v in categorias.items():
        print(c, ":", v)

def exportar(productos):
    with open("reporte.csv", "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        escritor.writerow(["id", "nombre", "categoria", "precio", "stock"])

        for p in productos:
            escritor.writerow([
                p["id"],
                p["nombre"],
                p["categoria"],
                p["precio"],
                p["stock"]
            ])

    print("Reporte generado")

productos = cargar_productos()

while True:

    print("""  SUPERMERCADO

1. Listar productos
2. Agregar producto
3. Buscar producto
4. Modificar stock
5. Eliminar producto
6. Mostrar por categoria
7. Estadisticas
8. Exportar CSV
9. Guardar y salir


""")

    opcion = input("Opcion: ")

    if opcion == "1":
        listar(productos)

    elif opcion == "2":
        agregar(productos)

    elif opcion == "3":
        buscar(productos)

    elif opcion == "4":
        modificar(productos)

    elif opcion == "5":
        eliminar(productos)

    elif opcion == "6":
        categoria(productos)

    elif opcion == "7":
        estadisticas(productos)

    elif opcion == "8":
        exportar(productos)

    elif opcion == "9":
        guardar_productos(productos)
        print("Datos guardados")
        break

    else:
        print("Opción incorrecta")