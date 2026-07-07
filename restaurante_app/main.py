# Punto de arranque del programa
# Importamos el servicio principal y los modelos
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

# ─────────────────────────────────────────
#  CREACIÓN DEL RESTAURANTE
# ─────────────────────────────────────────
print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===\n")

restaurante = Restaurante("El Sabor Nuestro", "Av. Amazonas 123, Quito")
print(restaurante)

# ─────────────────────────────────────────
#  CREACIÓN Y REGISTRO DE PRODUCTOS
# ─────────────────────────────────────────
print("\n[Registrando productos en el menú...]")

p1 = Producto("Sopa de pollo",     3.50, "entrada")
p2 = Producto("Seco de res",       6.00, "plato fuerte")
p3 = Producto("Llapingachos",      4.50, "plato fuerte")
p4 = Producto("Jugo de naranja",   1.50, "bebida")
p5 = Producto("Flan de caramelo",  2.00, "postre")

restaurante.agregar_producto(p1)
restaurante.agregar_producto(p2)
restaurante.agregar_producto(p3)
restaurante.agregar_producto(p4)
restaurante.agregar_producto(p5)

# Marcar un producto como no disponible
p5.cambiar_disponibilidad(False)

# ─────────────────────────────────────────
#  MOSTRAR MENÚ
# ─────────────────────────────────────────
restaurante.mostrar_menu()

# ─────────────────────────────────────────
#  CREACIÓN Y REGISTRO DE CLIENTES
# ─────────────────────────────────────────
print("\n[Registrando clientes...]")

c1 = Cliente("Matias Riofrio",  "0991234567")
c2 = Cliente("Carlos López",  "0987654321")

restaurante.agregar_cliente(c1)
restaurante.agregar_cliente(c2)

# ─────────────────────────────────────────
#  REGISTRO DE PEDIDOS
# ─────────────────────────────────────────
print("\n[Registrando pedidos...]")

# María pide sopa y jugo
c1.agregar_pedido(p1)
c1.agregar_pedido(p4)

# Carlos pide seco de res y llapingachos
c2.agregar_pedido(p2)
c2.agregar_pedido(p3)

# ─────────────────────────────────────────
#  MOSTRAR RESUMEN DE CLIENTES Y PEDIDOS
# ─────────────────────────────────────────
restaurante.mostrar_clientes()

print("=== FIN DEL SISTEMA ===")