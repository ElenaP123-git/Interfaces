import sys
from PySide6.QtCore import QDate, Slot
from PySide6.QtWidgets import QApplication, QDateEdit, QMainWindow


class VentanaFechaEntrega(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(450, 200)
        self.setMinimumSize(320, 150)

        # QDateEdit como widget central
        self.fecha_entrega = QDateEdit()

        # calendario desplegable
        self.fecha_entrega.setCalendarPopup(True)

        self.fecha_entrega.setDisplayFormat("dd/MM/yyyy")
        self.fecha_entrega.dateChanged.connect(self.actualizar_fecha)
        fecha_actual = QDate.currentDate()
        self.fecha_entrega.setDate(fecha_actual)

        # título inicial 
        self.setWindowTitle("Fecha de entrega: " + fecha_actual.toString("dd/MM/yyyy"))
        self.setCentralWidget(self.fecha_entrega)

    # Método receptor
    @Slot(QDate)
    def actualizar_fecha(self, fecha):
        texto_fecha = fecha.toString("dd/MM/yyyy")
        self.setWindowTitle("Fecha de entrega: " + texto_fecha)
        print("Nueva fecha de entrega seleccionada: " + texto_fecha)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaFechaEntrega()
    ventana.show()

    sys.exit(app.exec())