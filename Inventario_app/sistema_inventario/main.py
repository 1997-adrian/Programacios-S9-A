"""
Punto de entrada principal del sistema de gestión de inventarios.
Implementa la interfaz de usuario en consola con menú interactivo.
"""

from servicios.inventario import Inventario
from Modelos.producto import Producto
import sys


class MenuInventario:
    """
    Clase que gestiona la interfaz de usuario en consola.
    Proporciona un menú interactivo para operar con el inventario.
    """
    
    def __init__(self):
        """Inicializa el menú con un inventario vacío."""
        self.inventario = Inventario()
        self.opciones = {
            '1': self.agregar_producto,
            '2': self.eliminar_producto,
            '3': self.actualizar_producto,
            '4': self.buscar_producto,
            '5': self.listar_inventario,
            '6': self.salir
        }
    
    def mostrar_menu(self):
        """Muestra el menú principal con opciones disponibles."""
        print("\n" + "="*60)
        print(" " * 15 + "SISTEMA DE GESTIÓN DE INVENTARIOS")
        print("="*60)
        print("1. Añadir nuevo producto")
        print("2. Eliminar producto por ID")
        print("3. Actualizar producto (cantidad o precio)")
        print("4. Buscar producto por nombre")
        print("5. Listar todos los productos")
        print("6. Salir del sistema")
        print("="*60)
    
    def ejecutar(self):
        """Ejecuta el bucle principal del menú."""
        while True:
            self.mostrar_menu()
            opcion = input("\nSeleccione una opción (1-6): ").strip()
            accion = self.opciones.get(opcion)
            if accion:
                accion()
            else:
                print(self.colorear("\n❌ Opción inválida. Por favor seleccione una opción del 1 al 6.", 'rojo'))
    
    def agregar_producto(self):
        """Gestiona el proceso de añadir un nuevo producto."""
        print("\n--- AÑADIR NUEVO PRODUCTO ---")
        
        # Validar ID
        while True:
            try:
                id_producto = int(input("ID del producto (número positivo): ").strip())
                if id_producto <= 0:
                    print(self.colorear("❌ El ID debe ser un número positivo", 'rojo'))
                    continue
                # Verificar unicidad antes de crear el objeto
                if self.inventario.buscar_por_id(id_producto):
                    print(self.colorear(f"❌ Ya existe un producto con ID {id_producto}", 'rojo'))
                    continue
                break
            except ValueError:
                print(self.colorear("❌ Por favor ingrese un número entero válido", 'rojo'))
        
        # Validar nombre
        while True:
            nombre = input("Nombre del producto: ").strip()
            if len(nombre) == 0:
                print(self.colorear("❌ El nombre no puede estar vacío", 'rojo'))
                continue
            if len(nombre) > 100:
                print(self.colorear("❌ El nombre es demasiado largo (máx. 100 caracteres)", 'rojo'))
                continue
            break
        
        # Validar cantidad
        while True:
            try:
                cantidad = int(input("Cantidad inicial: ").strip())
                if cantidad < 0:
                    print(self.colorear("❌ La cantidad no puede ser negativa", 'rojo'))
                    continue
                break
            except ValueError:
                print(self.colorear("❌ Por favor ingrese un número entero válido", 'rojo'))
        
        # Validar precio
        while True:
            try:
                precio = float(input("Precio unitario ($): ").strip())
                if precio <= 0:
                    print(self.colorear("❌ El precio debe ser mayor a cero", 'rojo'))
                    continue
                break
            except ValueError:
                print(self.colorear("❌ Por favor ingrese un número válido", 'rojo'))
        
        # Crear y agregar producto
        try:
            producto = Producto(id_producto, nombre, cantidad, precio)
            if self.inventario.agregar_producto(producto):
                print(self.colorear(f"\n✅ Producto '{nombre}' agregado exitosamente con ID {id_producto}", 'verde'))
            else:
                print(self.colorear(f"\n❌ No se pudo agregar el producto (ID {id_producto} ya existe)", 'rojo'))
        except Exception as e:
            print(self.colorear(f"\n❌ Error al crear el producto: {str(e)}", 'rojo'))
    
    def eliminar_producto(self):
        """Gestiona el proceso de eliminación de un producto por ID."""
        print("\n--- ELIMINAR PRODUCTO ---")
        
        if self.inventario.esta_vacio():
            print(self.colorear("⚠️  El inventario está vacío. No hay productos para eliminar.", 'amarillo'))
            return
        
        while True:
            try:
                id_producto = int(input("ID del producto a eliminar: ").strip())
                if id_producto <= 0:
                    print(self.colorear("❌ El ID debe ser un número positivo", 'rojo'))
                    continue
                break
            except ValueError:
                print(self.colorear("❌ Por favor ingrese un número entero válido", 'rojo'))
        
        if self.inventario.eliminar_producto(id_producto):
            print(self.colorear(f"\n✅ Producto con ID {id_producto} eliminado exitosamente", 'verde'))
        else:
            print(self.colorear(f"\n❌ No se encontró ningún producto con ID {id_producto}", 'rojo'))
    
    def actualizar_producto(self):
        """Gestiona la actualización de cantidad o precio de un producto."""
        print("\n--- ACTUALIZAR PRODUCTO ---")
        
        if self.inventario.esta_vacio():
            print(self.colorear("⚠️  El inventario está vacío. No hay productos para actualizar.", 'amarillo'))
            return
        
        while True:
            try:
                id_producto = int(input("ID del producto a actualizar: ").strip())
                if id_producto <= 0:
                    print(self.colorear("❌ El ID debe ser un número positivo", 'rojo'))
                    continue
                break
            except ValueError:
                print(self.colorear("❌ Por favor ingrese un número entero válido", 'rojo'))
        
        producto = self.inventario.buscar_por_id(id_producto)
        if not producto:
            print(self.colorear(f"\n❌ No se encontró ningún producto con ID {id_producto}", 'rojo'))
            return
        
        print(f"\nProducto seleccionado: {producto.nombre}")
        print("¿Qué desea actualizar?")
        print("1. Cantidad")
        print("2. Precio")
        print("3. Ambos")
        
        opcion = input("Seleccione una opción (1-3): ").strip()
        
        if opcion in ('1', '3'):
            while True:
                try:
                    nueva_cantidad = int(input("Nueva cantidad: ").strip())
                    if nueva_cantidad < 0:
                        print(self.colorear("❌ La cantidad no puede ser negativa", 'rojo'))
                        continue
                    self.inventario.actualizar_cantidad(id_producto, nueva_cantidad)
                    print(self.colorear(f"✅ Cantidad actualizada a {nueva_cantidad}", 'verde'))
                    break
                except ValueError:
                    print(self.colorear("❌ Por favor ingrese un número entero válido", 'rojo'))
        
        if opcion in ('2', '3'):
            while True:
                try:
                    nuevo_precio = float(input("Nuevo precio ($): ").strip())
                    if nuevo_precio <= 0:
                        print(self.colorear("❌ El precio debe ser mayor a cero", 'rojo'))
                        continue
                    self.inventario.actualizar_precio(id_producto, nuevo_precio)
                    print(self.colorear(f"✅ Precio actualizado a ${nuevo_precio:.2f}", 'verde'))
                    break
                except ValueError:
                    print(self.colorear("❌ Por favor ingrese un número válido", 'rojo'))
    
    def buscar_producto(self):
        """Gestiona la búsqueda de productos por nombre (coincidencia parcial)."""
        print("\n--- BUSCAR PRODUCTO POR NOMBRE ---")
        
        if self.inventario.esta_vacio():
            print(self.colorear("⚠️  El inventario está vacío. No hay productos para buscar.", 'amarillo'))
            return
        
        termino = input("Ingrese el nombre o parte del nombre a buscar: ").strip()
        
        if not termino:
            print(self.colorear("❌ El término de búsqueda no puede estar vacío", 'rojo'))
            return
        
        resultados = self.inventario.buscar_por_nombre(termino)
        
        if resultados:
            print(self.colorear(f"\n✅ Se encontraron {len(resultados)} resultado(s):", 'verde'))
            print("-" * 70)
            for producto in resultados:
                print(producto)
            print("-" * 70)
        else:
            print(self.colorear(f"\n❌ No se encontraron productos que coincidan con '{termino}'", 'rojo'))
    
    def listar_inventario(self):
        """Muestra todos los productos del inventario."""
        print("\n--- INVENTARIO COMPLETO ---")
        
        productos = self.inventario.obtener_todos()
        
        if not productos:
            print(self.colorear("📦 El inventario está vacío.", 'amarillo'))
            return
        
        print(f"\nTotal de productos: {len(productos)}\n")
        print("-" * 70)
        print(f"{'ID':<6} | {'NOMBRE':<25} | {'CANTIDAD':<10} | {'PRECIO':<12}")
        print("-" * 70)
        
        # Ordenar por ID para mejor presentación
        for producto in sorted(productos, key=lambda p: p.id_producto):
            print(f"{producto.id_producto:<6} | {producto.nombre:<25} | {producto.cantidad:<10} | ${producto.precio:<11.2f}")
        
        print("-" * 70)
    
    def salir(self):
        """Finaliza la ejecución del programa."""
        print("\n" + "="*60)
        print(" " * 18 + "¡GRACIAS POR USAR EL SISTEMA!")
        print(" " * 15 + "Sesión finalizada correctamente")
        print("="*60 + "\n")
        sys.exit(0)
    
    @staticmethod
    def colorear(texto: str, color: str) -> str:
        """
        Aplica colores ANSI al texto para mejorar la experiencia visual.
        Funciona en terminales que soporten códigos ANSI (la mayoría modernas).
        """
        colores = {
            'verde': '\033[92m',
            'rojo': '\033[91m',
            'amarillo': '\033[93m',
            'azul': '\033[94m',
            'reset': '\033[0m'
        }
        return f"{colores.get(color, '')}{texto}{colores['reset']}"


if __name__ == "__main__":
    # Inicializar y ejecutar el menú
    menu = MenuInventario()
    
    # Productos de ejemplo para facilitar las pruebas (opcional)
    print(MenuInventario.colorear("💡 Iniciando sistema de inventarios...", 'azul'))
    print(MenuInventario.colorear("💡 Se han cargado 3 productos de ejemplo para facilitar las pruebas.\n", 'azul'))
    
    ejemplos = [
        Producto(1, "Laptop Dell", 15, 799.99),
        Producto(2, "Mouse Logitech", 50, 24.99),
        Producto(3, "Teclado Mecánico", 30, 89.99)
    ]
    
    for prod in ejemplos:
        menu.inventario.agregar_producto(prod)
    
    menu.ejecutar()