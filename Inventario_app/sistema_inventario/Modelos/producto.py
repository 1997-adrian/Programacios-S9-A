"""
Módulo que define la clase Producto.
Representa la entidad principal del sistema de inventarios.
"""

class Producto:
    """
    Clase que representa un producto en el inventario.
    
    Atributos:
        id_producto (int): Identificador único del producto
        nombre (str): Nombre descriptivo del producto
        cantidad (int): Cantidad disponible en inventario
        precio (float): Precio unitario del producto
    """
    
    def __init__(self, id_producto: int, nombre: str, cantidad: int, precio: float):
        """
        Constructor de la clase Producto.
        
        Args:
            id_producto: ID único del producto
            nombre: Nombre del producto (mínimo 1 carácter)
            cantidad: Cantidad en inventario (debe ser >= 0)
            precio: Precio unitario (debe ser > 0)
        
        Raises:
            ValueError: Si los parámetros no cumplen con las validaciones
        """
        self._validar_id(id_producto)
        self._validar_nombre(nombre)
        self._validar_cantidad(cantidad)
        self._validar_precio(precio)
        
        self._id_producto = id_producto
        self._nombre = nombre.strip()
        self._cantidad = cantidad
        self._precio = precio
    
    # ===== GETTERS =====
    @property
    def id_producto(self) -> int:
        """Retorna el ID del producto."""
        return self._id_producto
    
    @property
    def nombre(self) -> str:
        """Retorna el nombre del producto."""
        return self._nombre
    
    @property
    def cantidad(self) -> int:
        """Retorna la cantidad disponible."""
        return self._cantidad
    
    @property
    def precio(self) -> float:
        """Retorna el precio del producto."""
        return self._precio
    
    # ===== SETTERS =====
    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        """Establece un nuevo nombre para el producto."""
        self._validar_nombre(nuevo_nombre)
        self._nombre = nuevo_nombre.strip()
    
    @cantidad.setter
    def cantidad(self, nueva_cantidad: int):
        """Establece una nueva cantidad para el producto."""
        self._validar_cantidad(nueva_cantidad)
        self._cantidad = nueva_cantidad
    
    @precio.setter
    def precio(self, nuevo_precio: float):
        """Establece un nuevo precio para el producto."""
        self._validar_precio(nuevo_precio)
        self._precio = nuevo_precio
    
    # ===== VALIDACIONES PRIVADAS =====
    @staticmethod
    def _validar_id(id_producto: int):
        """Valida que el ID sea un entero positivo."""
        if not isinstance(id_producto, int) or id_producto <= 0:
            raise ValueError("El ID debe ser un número entero positivo")
    
    @staticmethod
    def _validar_nombre(nombre: str):
        """Valida que el nombre no esté vacío y tenga longitud razonable."""
        if not isinstance(nombre, str) or len(nombre.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío")
        if len(nombre.strip()) > 100:
            raise ValueError("El nombre es demasiado largo (máx. 100 caracteres)")
    
    @staticmethod
    def _validar_cantidad(cantidad: int):
        """Valida que la cantidad sea un entero no negativo."""
        if not isinstance(cantidad, int) or cantidad < 0:
            raise ValueError("La cantidad debe ser un número entero no negativo")
    
    @staticmethod
    def _validar_precio(precio: float):
        """Valida que el precio sea un número positivo."""
        if not isinstance(precio, (int, float)) or precio <= 0:
            raise ValueError("El precio debe ser un número positivo")
    
    # ===== MÉTODOS ADICIONALES =====
    def __str__(self) -> str:
        """Representación en cadena del producto para mostrar en consola."""
        return (f"ID: {self._id_producto:4d} | "
                f"Nombre: {self._nombre:<25} | "
                f"Cantidad: {self._cantidad:4d} | "
                f"Precio: ${self._precio:>8.2f}")
    
    def __repr__(self) -> str:
        """Representación formal del objeto."""
        return f"Producto(id={self._id_producto}, nombre='{self._nombre}', cantidad={self._cantidad}, precio={self._precio})"
    
    def to_dict(self) -> dict:
        """Convierte el objeto a un diccionario (útil para serialización)."""
        return {
            "id": self._id_producto,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }