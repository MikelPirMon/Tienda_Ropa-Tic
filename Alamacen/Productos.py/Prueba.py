import json
import os

ARCHIVO = "almacen/data.json"
STOCK_ALERTA = 5


# ============================
# Manejo de archivo JSON
# ============================

def cargar_datos():
    if not os.path.exists(ARCHIVO):
        return {"productos": [], "ventas": []}

    with open(ARCHIVO, "r") as f:
        return json.load(f)


def guardar_datos(data):
    with open(ARCHIVO, "w") as f:
        json.dump(data, f, indent=4)


# ============================
# Clase Producto
# ============================

class Producto:
    def __init__(self, nombre, categoria, stock, precio_compra, precio_venta):
        self.nombre = nombre
        self.categoria = categoria
        self.stock = stock
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta

    def to_dict(self):
        return self.__dict__


# ============================
# Sistema de Inventario PRO
# ============================

def agregar_producto():
    data = cargar_datos()

    nombre = input("Nombre producto: ")
    categoria = input("Categoría: ")
    stock = int(input("Stock: "))
    pc = float(input("Precio compra: "))
    pv = float(input("Precio venta: "))

    producto = Producto(nombre, categoria, stock, pc, pv)

    data["productos"].append(producto.to_dict())

    guardar_datos(data)

    print("✅ Producto guardado")


def listar_productos():
    data = cargar_datos()

    print("\n===== INVENTARIO =====")

    for p in data["productos"]:
        print(f"\nNombre: {p['nombre']}")
        print(f"Categoría: {p['categoria']}")
        print(f"Stock: {p['stock']}")

        if p["stock"] <= STOCK_ALERTA:
            print("⚠️ ALERTA: Stock bajo")


def vender_producto():
    data = cargar_datos()

    nombre = input("Producto a vender: ")
    cantidad = int(input("Cantidad: "))

    for p in data["productos"]:
        if p["nombre"].lower() == nombre.lower():

            if p["stock"] < cantidad:
                print("❌ Stock insuficiente")
                return

            # Reducir stock
            p["stock"] -= cantidad

            # Registrar venta
            venta = {
                "producto": p["nombre"],
                "cantidad": cantidad,
                "ganancia": (p["precio_venta"] - p["precio_compra"]) * cantidad
            }

            data["ventas"].append(venta)

            guardar_datos(data)

            print("✅ Venta registrada")
            return

    print("❌ Producto no encontrado")


def ver_ventas():
    data = cargar_datos()

    print("\n===== HISTORIAL DE VENTAS =====")

    total = 0

    for v in data["ventas"]:
        print(v)
        total += v["ganancia"]

    print(f"\n💰 Ganancia total: {total}")


# ============================
# MENU PRO
# ============================

def menu():
    while True:
        print("\n===== SISTEMA ALMACÉN PRO =====")
        print("1. Agregar producto")
        print("2. Listar inventario")
        print("3. Vender producto")
        print("4. Ver historial ventas")
        print("5. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            agregar_producto()

        elif opcion == "2":
            listar_productos()

        elif opcion == "3":
            vender_producto()

        elif opcion == "4":
            ver_ventas()

        elif opcion == "5":
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()