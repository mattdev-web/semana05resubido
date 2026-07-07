# Servicio principal que gestiona las operaciones del restaurante
# Importamos los modelos necesarios
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    
    def __init__(self, nombre, direccion):
        # Atributos del restaurante
        self.nombre = nombre
        self.direccion = direccion
        self.productos = []    # Lista de productos en el menú
        self.clientes = []     # Lista de clientes registrados
    
    def agregar_producto(self, producto):
        """Agrega un producto al menú del restaurante."""
        self.productos.append(producto)
        print(f"  Producto '{producto.nombre}' agregado al menú.")
    
    def agregar_cliente(self, cliente):
        """Registra un nuevo cliente en el sistema."""
        self.clientes.append(cliente)
        print(f"  Cliente '{cliente.nombre}' registrado.")
    
    def mostrar_menu(self):
        """Muestra todos los productos disponibles en el menú."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        disponibles = [p for p in self.productos if p.disponible]
        if not disponibles:
            print("  No hay productos disponibles.")
        else:
            for producto in disponibles:
                print(f"  {producto}")
    
    def mostrar_clientes(self):
        """Muestra todos los clientes registrados y sus pedidos."""
        print(f"\n--- CLIENTES REGISTRADOS ({len(self.clientes)}) ---")
        for cliente in self.clientes:
            print(f"  {cliente}")
            cliente.mostrar_pedidos()
            print(f"  Total a pagar: ${cliente.calcular_total():.2f}")
            print()
    
    def __str__(self):
        return f"Restaurante: {self.nombre} | Dirección: {self.direccion} | Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"