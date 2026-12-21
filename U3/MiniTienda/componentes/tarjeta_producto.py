from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class TarjetaProducto(QWidget):
    """Tarjeta visual reutilizable que muestra un producto y permite añadirlo al carrito.

    Muestra el nombre, la descripción (multilínea), el precio formateado en euros,
    el stock disponible, el estado de disponibilidad (Disponible o Agotado)
    y un botón Añadir al carrito.

    Parámetros del constructor:
        nombre (str): Nombre del producto.
        descripcion (str): Descripción breve del producto.
        precio (float): Precio unitario en euros.
        stock (int, opcional): Unidades disponibles iniciales. Por defecto es 1.
        parent (QWidget | None, opcional): Widget padre en la jerarquía de Qt.

    Métodos públicos:
        set_precio(precio): Actualiza el precio mostrado en la tarjeta.
        set_stock(stock): Actualiza las unidades, la disponibilidad y el estado del botón.
        anadir_al_carrito(): Descuenta una unidad si hay stock y emite la señal.

    Señales:
        producto_anadido (Signal(str)): Se emite tras añadir correctamente una unidad,
            enviando como argumento el nombre del producto.
    """

    producto_anadido = Signal(str)

    def __init__(
        self,
        nombre: str,
        descripcion: str,
        precio: float,
        stock: int = 1,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self._nombre = nombre
        self._descripcion = descripcion
        self._precio = float(precio)
        self._stock = int(stock)

        self.setObjectName("tarjetaProducto")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._construir_ui()
        self._aplicar_estilos()
        self._conectar_senales()

        # Inicializar textos y estado según los valores recibidos
        self.set_precio(self._precio)
        self.set_stock(self._stock)

    def _construir_ui(self) -> None:
        """Crea y organiza los widgets internos mediante layouts anidados."""
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(16, 16, 16, 16)
        layout_principal.setSpacing(8)

        self.lbl_nombre = QLabel(self._nombre)
        self.lbl_nombre.setObjectName("nombreProducto")
        self.lbl_nombre.setWordWrap(True)

        self.lbl_descripcion = QLabel(self._descripcion)
        self.lbl_descripcion.setObjectName("descripcionProducto")
        self.lbl_descripcion.setWordWrap(True)

        self.lbl_precio = QLabel()
        self.lbl_precio.setObjectName("precioProducto")

        layout_estado = QHBoxLayout()
        layout_estado.setSpacing(8)

        self.lbl_stock = QLabel()
        self.lbl_stock.setObjectName("stockProducto")

        self.lbl_disponibilidad = QLabel()
        self.lbl_disponibilidad.setObjectName("disponibilidadProducto")

        layout_estado.addWidget(self.lbl_stock)
        layout_estado.addStretch()
        layout_estado.addWidget(self.lbl_disponibilidad)

        self.btn_anadir = QPushButton("Añadir al carrito")
        self.btn_anadir.setObjectName("btnAnadirCarrito")
        self.btn_anadir.setCursor(Qt.CursorShape.PointingHandCursor)

        layout_principal.addWidget(self.lbl_nombre)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addWidget(self.lbl_precio)
        layout_principal.addLayout(layout_estado)
        layout_principal.addStretch()
        layout_principal.addWidget(self.btn_anadir)

    def _aplicar_estilos(self) -> None:
        """Aplica la hoja de estilo QSS al componente y sus widgets internos."""
        self.setStyleSheet(
            """
            QWidget#tarjetaProducto {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 10px;
            }

            QLabel#nombreProducto {
                color: #0f172a;
                font-size: 16px;
                font-weight: bold;
            }

            QLabel#descripcionProducto {
                color: #475569;
                font-size: 13px;
            }

            QLabel#precioProducto {
                color: #1d4ed8;
                font-size: 15px;
                font-weight: bold;
                margin-top: 4px;
            }

            QLabel#stockProducto {
                color: #334155;
                font-size: 12px;
            }

            QLabel#disponibilidadProducto {
                color: #0f766e;
                font-size: 12px;
                font-weight: bold;
            }

            QPushButton#btnAnadirCarrito {
                background-color: #2563eb;
                color: #ffffff;
                border: none;
                border-radius: 6px;
                padding: 9px 14px;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton#btnAnadirCarrito:hover {
                background-color: #1d4ed8;
            }

            QPushButton#btnAnadirCarrito:disabled {
                background-color: #cbd5e1;
                color: #64748b;
            }
            """
        )

    def _conectar_senales(self) -> None:
        """Conecta las señales internas del componente."""
        self.btn_anadir.clicked.connect(self.anadir_al_carrito)

    @staticmethod
    def _formatear_precio(precio: float) -> str:
        """Formatea un importe numérico al formato europeo con dos decimales."""
        return f"{precio:.2f}".replace(".", ",") + " €"

    def set_precio(self, precio: float) -> None:
        """Modifica el precio mostrado en la tarjeta.

        Args:
            precio (float): Nuevo precio unitario en euros.
        """
        self._precio = float(precio)
        self.lbl_precio.setText(self._formatear_precio(self._precio))

    def set_stock(self, stock: int) -> None:
        """Actualiza las unidades disponibles, la disponibilidad y el botón.

        Args:
            stock (int): Nuevo número de unidades en stock.
        """
        self._stock = max(0, int(stock))
        self.lbl_stock.setText(f"Stock: {self._stock}")

        if self._stock > 0:
            self.lbl_disponibilidad.setText("Disponible")
            self.btn_anadir.setEnabled(True)
        else:
            self.lbl_disponibilidad.setText("Agotado")
            self.btn_anadir.setEnabled(False)

    def anadir_al_carrito(self) -> None:
        """Gestiona la acción de añadir una unidad del producto al carrito.

        Si hay stock disponible, reduce el stock en una unidad, actualiza la vista
        y emite la señal producto_anadido con el nombre del producto.
        Si el producto está agotado (stock 0), no modifica el stock ni emite señal.
        """
        if self._stock <= 0:
            return

        self.set_stock(self._stock - 1)
        self.producto_anadido.emit(self._nombre)
