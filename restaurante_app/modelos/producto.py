# Clase que representa un producto disponible en el restaurante
class Producto:
    
    def __init__(self, nombre, precio, categoria):
        # Atributos principales del producto
        self.nombre = nombre
        self.precio = precio          # Precio en dólares
        self.categoria = categoria    # Ej: "entrada", "plato fuerte", "bebida", "postre"
        self.disponible = True        # Por defecto el producto está disponible
    
    def cambiar_disponibilidad(self, estado):
        """Cambia si el producto está disponible o no en el menú."""
        self.disponible = estado
    
    def aplicar_descuento(self, porcentaje):
        """Aplica un descuento al precio del producto."""
        self.precio = self.precio * (1 - porcentaje / 100)
    
    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"
        return f"[{self.categoria.upper()}] {self.nombre} - ${self.precio:.2f} ({estado})"