import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QDoubleSpinBox, QMainWindow, QSpinBox


class VentanaParticipantes(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(450, 200)
        self.setMinimumSize(320, 150)

        # QSpinBox como widget central
        self.participantes = QSpinBox()

        self.participantes.setRange(1, 30)

        # sufijo «personas»
        self.participantes.setSuffix(" personas")

        self.participantes.valueChanged.connect(self.actualizar_participantes)

        # Configurar inicialmente 15 participantes
        self.participantes.setValue(15)

        self.setWindowTitle("Participantes: " + str(self.participantes.value()))
        self.setCentralWidget(self.participantes)

    @Slot(int)
    def actualizar_participantes(self, valor):
        # Actualiza el título de la ventana y registra el cambio en consola
        self.setWindowTitle("Participantes: " + str(valor))
        print("Número de participantes actualizado: " + str(valor) + " personas")

# AMPLIACIÓN

class VentanaPrecioCurso(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(450, 200)
        self.setMinimumSize(320, 150)

        self.precio = QDoubleSpinBox()
        self.precio.setRange(0.0, 2000.0)
        self.precio.setDecimals(2)
        self.precio.setSingleStep(5.0)
        self.precio.setSuffix(" €")

        self.precio.valueChanged.connect(self.actualizar_precio)

        # Valor inicial de ejemplo
        self.precio.setValue(50.00)
        self.setWindowTitle("Precio de inscripción: " + f"{self.precio.value():.2f}" + " €")

        self.setCentralWidget(self.precio)

    @Slot(float)
    def actualizar_precio(self, importe):
        self.setWindowTitle("Precio de inscripción: " + f"{importe:.2f}" + " €")
        print("Nuevo precio de inscripción: " + str(importe) + " €")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaParticipantes()

    ventana.show()
    sys.exit(app.exec())