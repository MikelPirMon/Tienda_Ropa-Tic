class Producto:
    def __init__(self, nombre, categoria, stock, precio_compra, precio_venta):
        self.nombre = nombre
        self.categoria = categoria
        self.stock = stock
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        return False