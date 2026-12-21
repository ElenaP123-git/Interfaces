import sys

from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from componentes.tarjeta_producto import TarjetaProducto


class VentanaReutilizacion(QWidget):
    """Ventana secundaria que reutiliza TarjetaProducto sin modificarlo."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Ejemplo de reutilización — Ofertas flash")
        self.resize(680, 300)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        titulo = QLabel("Selección rápida de accesorios")
        titulo.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(titulo)

        fila = QHBoxLayout()
        fila.setSpacing(14)

        tarjeta_cable = TarjetaProducto(
            "Cable HDMI 2.1",
            "Soporte 4K a 120 Hz y recubrimiento trenzado de 2 metros.",
            12.99,
            stock=2,
        )
        tarjeta_hub = TarjetaProducto(
            "Hub USB-C 4 puertos",
            "Carcasa de aluminio compacta con transferencia USB 3.2.",
            24.99,
        )

        self.lbl_log = QLabel("Sin selecciones todavía.")
        tarjeta_cable.producto_anadido.connect(self._on_producto_anadido)
        tarjeta_hub.producto_anadido.connect(self._on_producto_anadido)

        fila.addWidget(tarjeta_cable)
        fila.addWidget(tarjeta_hub)
        layout.addLayout(fila)
        layout.addWidget(self.lbl_log)

    def _on_producto_anadido(self, nombre: str) -> None:
        self.lbl_log.setText(f"Seleccionado en esta vista: {nombre}")


def main() -> None:
    app = QApplication(sys.argv)
    ventana = VentanaReutilizacion()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
