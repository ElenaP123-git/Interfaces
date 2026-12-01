import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import QApplication, QDial, QMainWindow, QSlider


class VentanaVolumen(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(450, 200)
        self.setMinimumSize(320, 150)

        # QSlider horizontal como widget central
        self.volumen = QSlider(Qt.Orientation.Horizontal)

        self.volumen.setRange(0, 100)
        self.volumen.valueChanged.connect(self.actualizar_volumen)
        self.volumen.setValue(50)
        self.setWindowTitle("Volumen: " + str(self.volumen.value()) + "%")
        self.setCentralWidget(self.volumen)

    @Slot(int)
    def actualizar_volumen(self, valor):
        # 5 y 6. Actualizar título y registrar cada cambio en consola
        self.setWindowTitle("Volumen: " + str(valor) + "%")
        print("Volumen ajustado a: " + str(valor) + "%")

# AMPLIACIÓN
class VentanaDialVolumen(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(400, 250)
        self.setMinimumSize(300, 200)

        self.dial = QDial()
        self.dial.setRange(0, 100)

        self.dial.valueChanged.connect(self.actualizar_dial)

        self.dial.setValue(50)
        self.setWindowTitle("Volumen (Dial): " + str(self.dial.value()) + "%")

        self.setCentralWidget(self.dial)

    @Slot(int)
    def actualizar_dial(self, valor):
        self.setWindowTitle("Volumen (Dial): " + str(valor) + "%")
        print("Valor del dial: " + str(valor) + "%")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaVolumen()
    # ventana = VentanaDialVolumen()

    ventana.show()
    sys.exit(app.exec())