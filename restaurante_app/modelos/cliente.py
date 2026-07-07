# Clase que representa a un cliente del restaurante
class Cliente:
    
    def __init__(self, nombre, telefono):
        # Atributos del cliente
        self.nombre = nombre
        self.telefono = telefono
        self.pedidos = []    # Lista de pedidos realizados por el cliente
    
    def agregar_pedido(self, producto):
        """Agrega un producto al historial de pedidos del cliente."""
        self.pedidos.append(producto)
    
    def calcular_total(self):
        """Calcula el total a pagar sumando los precios de todos los pedidos."""
        return sum(p.precio for p in self.pedidos)
    
    def mostrar_pedidos(self):
        """Muestra todos los pedidos realizados por el cliente."""
        if not self.pedidos:
            print(f"  El cliente {self.nombre} no tiene pedidos registrados.")
        else:
            for pedido in self.pedidos:
                print(f"  - {pedido}")
    
    def __str__(self):
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Pedidos: {len(self.pedidos)}"