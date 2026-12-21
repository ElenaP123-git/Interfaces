"""Aplicación principal MiniTienda basada en TarjetaProducto."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from componentes.tarjeta_producto import TarjetaProducto


class MiniTienda(QWidget):
    """Ventana principal de la tienda con catálogo y resumen del carrito."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("MiniTienda")
        self.resize(860, 560)

        self._total_unidades = 0
        self._ultimo_producto = "Ninguno"

        self._construir_ui()

    def _construir_ui(self) -> None:
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(24, 24, 24, 24)
        layout_principal.setSpacing(18)

        lbl_titulo = QLabel("MiniTienda — Catálogo de productos")
        lbl_titulo.setAlignment(Qt.AlignmentFlag.AlignLeft)
        lbl_titulo.setStyleSheet("font-size: 22px; font-weight: bold; color: #0f172a;")
        layout_principal.addWidget(lbl_titulo)

        grid_productos = QGridLayout()
        grid_productos.setSpacing(16)

        productos = [
            TarjetaProducto(
                "Teclado mecánico",
                "Interruptores táctiles, retroiluminación blanca y cable USB-C desmontable.",
                69.99,
                stock=4,
            ),
            TarjetaProducto(
                "Ratón inalámbrico",
                "Sensor óptico de precisión, diseño ergonómico y batería recargable.",
                29.50,
                stock=3,
            ),
            TarjetaProducto(
                "Alfombrilla XL",
                "Superficie de tejido suave con base antideslizante y bordes cosidos.",
                14.95,
                stock=1,
            ),
            TarjetaProducto(
                "Auriculares USB",
                "Sonido estéreo con micrófono abatible y almohadillas acolchadas.",
                44.00,
                stock=0,
            ),
        ]

        for indice, tarjeta in enumerate(productos):
            tarjeta.producto_anadido.connect(self._actualizar_resumen_carrito)
            fila = indice // 2
            columna = indice % 2
            grid_productos.addWidget(tarjeta, fila, columna)

        layout_principal.addLayout(grid_productos)

        grupo_resumen = QGroupBox("Resumen del carrito")
        layout_resumen = QHBoxLayout(grupo_resumen)
        layout_resumen.setContentsMargins(16, 14, 16, 14)

        self.lbl_total = QLabel("Productos añadidos: 0")
        self.lbl_ultimo = QLabel("Último producto añadido: Ninguno")

        layout_resumen.addWidget(self.lbl_total)
        layout_resumen.addStretch()
        layout_resumen.addWidget(self.lbl_ultimo)

        layout_principal.addWidget(grupo_resumen)

    def _actualizar_resumen_carrito(self, nombre_producto: str) -> None:
        """Actualiza el contador y el último producto al recibir producto_anadido."""
        self._total_unidades += 1
        self._ultimo_producto = nombre_producto

        self.lbl_total.setText(f"Productos añadidos: {self._total_unidades}")
        self.lbl_ultimo.setText(f"Último producto añadido: {self._ultimo_producto}")


def main() -> None:
    app = QApplication(sys.argv)
    ventana = MiniTienda()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
