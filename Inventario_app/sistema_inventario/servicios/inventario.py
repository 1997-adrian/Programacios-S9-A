"""
Módulo que gestiona la lógica de operaciones del inventario.
Contiene la clase Inventario que administra la colección de productos.
"""

from typing import List, Optional
from Modelos.producto import Producto


class Inventario:
    """
    Clase que gestiona la colección de productos en el sistema.
    
    Atributos:
        _productos (List[Producto]): Lista interna que almacena los productos
    """
    
    def __init__(self):
        """Inicializa un inventario vacío."""
        self._productos: List[Producto] = []
    
    def agregar_producto(self, producto: Producto) -> bool:
        """
        Añade un nuevo producto al inventario.
        
        Args:
            producto: Instancia de Producto a agregar
            
        Returns:
            True si se agregó exitosamente, False si el ID ya existe
            
        Raises:
            TypeError: Si el argumento no es una instancia de Producto
        """
        if not isinstance(producto, Producto):
            raise TypeError("El argumento debe ser una instancia de Producto")
        
        # Validar ID único
        if self.buscar_por_id(producto.id_producto) is not None:
            return False
        
        self._productos.append(producto)
        return True
    
    def eliminar_producto(self, id_producto: int) -> bool:
        """
        Elimina un producto del inventario por su ID.
        
        Args:
            id_producto: ID del producto a eliminar
            
        Returns:
            True si se eliminó exitosamente, False si no se encontró
        """
        producto = self.buscar_por_id(id_producto)
        if producto:
            self._productos.remove(producto)
            return True
        return False
    
    def actualizar_cantidad(self, id_producto: int, nueva_cantidad: int) -> bool:
        """
        Actualiza la cantidad de un producto existente.
        
        Args:
            id_producto: ID del producto a actualizar
            nueva_cantidad: Nueva cantidad a establecer
            
        Returns:
            True si se actualizó exitosamente, False si no se encontró el producto
        """
        producto = self.buscar_por_id(id_producto)
        if producto:
            producto.cantidad = nueva_cantidad
            return True
        return False
    
    def actualizar_precio(self, id_producto: int, nuevo_precio: float) -> bool:
        """
        Actualiza el precio de un producto existente.
        
        Args:
            id_producto: ID del producto a actualizar
            nuevo_precio: Nuevo precio a establecer
            
        Returns:
            True si se actualizó exitosamente, False si no se encontró el producto
        """
        producto = self.buscar_por_id(id_producto)
        if producto:
            producto.precio = nuevo_precio
            return True
        return False
    
    def buscar_por_id(self, id_producto: int) -> Optional[Producto]:
        """
        Busca un producto por su ID.
        
        Args:
            id_producto: ID a buscar
            
        Returns:
            Producto si se encuentra, None en caso contrario
        """
        for producto in self._productos:
            if producto.id_producto == id_producto:
                return producto
        return None
    
    def buscar_por_nombre(self, nombre_busqueda: str) -> List[Producto]:
        """
        Busca productos cuyo nombre contenga la cadena proporcionada (búsqueda parcial e insensible a mayúsculas).
        
        Args:
            nombre_busqueda: Cadena a buscar dentro de los nombres de productos
            
        Returns:
            Lista de productos que coinciden con la búsqueda (vacía si no hay coincidencias)
        """
        if not nombre_busqueda or not isinstance(nombre_busqueda, str):
            return []
        
        termino = nombre_busqueda.strip().lower()
        return [
            producto for producto in self._productos
            if termino in producto.nombre.lower()
        ]
    
    def obtener_todos(self) -> List[Producto]:
        """
        Retorna una copia de la lista completa de productos.
        
        Returns:
            Lista con todos los productos del inventario
        """
        return self._productos.copy()
    
    def esta_vacio(self) -> bool:
        """Verifica si el inventario está vacío."""
        return len(self._productos) == 0
    
    def obtener_tamaño(self) -> int:
        """Retorna la cantidad de productos en el inventario."""
        return len(self._productos)