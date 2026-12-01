import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QPushButton,
)


class VentanaGestionTarea(QMainWindow):
    def __init__(self):
        super().__init__()

        self.estado_tarea = "Pendiente"
        self.setWindowTitle("Gestión de tarea — Estado: " + self.estado_tarea)
        self.resize(460, 220)
        self.setMinimumSize(320, 160)

        self.boton_gestionar = QPushButton("Gestionar tarea")
        self.boton_gestionar.clicked.connect(self.gestionar_tarea)
        self.setCentralWidget(self.boton_gestionar)

    @Slot()
    def gestionar_tarea(self):
        caja = QMessageBox(self)
        caja.setWindowTitle("Gestionar tarea")
        caja.setText("¿Qué deseas hacer con la tarea actual?")
        caja.setIcon(QMessageBox.Icon.Question)

        # Botones personalizados mediante addButton()
        btn_completar = caja.addButton("Completar", QMessageBox.ButtonRole.AcceptRole)
        btn_posponer = caja.addButton("Posponer", QMessageBox.ButtonRole.ActionRole)
        btn_mantener = caja.addButton(
            "Mantener sin cambios", QMessageBox.ButtonRole.RejectRole
        )

        # Configurar "Mantener sin cambios" como opción de cancelación (Escape / cierre)
        caja.setEscapeButton(btn_mantener)
        caja.setDefaultButton(btn_mantener)

        caja.exec()

        pulsado = caja.clickedButton()

        if pulsado == btn_completar:
            self.estado_tarea = "Completada"
            self.setWindowTitle("Gestión de tarea — Tarea completada")
            print("Tarea completada")
        elif pulsado == btn_posponer:
            self.estado_tarea = "Pospuesta"
            self.setWindowTitle("Gestión de tarea — Tarea pospuesta")
            print("Tarea pospuesta")
        else:
            # Incluye pulsar "Mantener sin cambios", Escape o cerrar el diálogo
            self.setWindowTitle("Gestión de tarea — Sin cambios")
            print("Sin cambios")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaGestionTarea()
    ventana.show()

    sys.exit(app.exec())