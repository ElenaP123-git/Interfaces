import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
)


class DialogoModo(QDialog):
    def __init__(self, modo_actual="Modo A", parent=None):
        super().__init__(parent)

        self.setWindowTitle("Seleccionar modo de funcionamiento")
        self.resize(360, 180)
        self.setMinimumSize(300, 150)

        layout = QVBoxLayout(self)

        etiqueta = QLabel("Elige el modo de funcionamiento:")
        layout.addWidget(etiqueta)

        # QComboBox con "Modo A" y "Modo B"
        self.combo_modo = QComboBox()
        self.combo_modo.addItems(["Modo A", "Modo B"])

        indice_actual = self.combo_modo.findText(modo_actual)
        if indice_actual >= 0:
            self.combo_modo.setCurrentIndex(indice_actual)

        layout.addWidget(self.combo_modo)

        # Etiqueta para mostrar la ayuda sin cerrar el diálogo
        self.etiqueta_ayuda = QLabel("")
        self.etiqueta_ayuda.setWordWrap(True)
        layout.addWidget(self.etiqueta_ayuda)

        # Botones "Aceptar", "Cancelar" y "Ayuda" con QDialogButtonBox
        botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
            | QDialogButtonBox.StandardButton.Help
        )

        botones.button(QDialogButtonBox.StandardButton.Ok).setText("Aceptar")
        botones.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
        botones.button(QDialogButtonBox.StandardButton.Help).setText("Ayuda")

        # Botón "Ayuda" muestra una explicación sin cerrar el diálogo
        botones.helpRequested.connect(self.mostrar_ayuda)
        botones.accepted.connect(self.accept)
        botones.rejected.connect(self.reject)

        layout.addWidget(botones)

    @Slot()
    def mostrar_ayuda(self):
        self.etiqueta_ayuda.setText(
            "Ayuda: selecciona 'Modo A' o 'Modo B' y pulsa 'Aceptar' para aplicar el cambio, "
            "o 'Cancelar' para mantener el modo actual."
        )


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.modo_activo = "Modo A"
        self.dialogo = None

        self.setWindowTitle(self.modo_activo + " activado")
        self.resize(460, 220)
        self.setMinimumSize(320, 160)

        # Botón "Elegir modo" en la ventana principal
        self.boton_elegir = QPushButton("Elegir modo")
        self.boton_elegir.clicked.connect(self.abrir_dialogo_modo)
        self.setCentralWidget(self.boton_elegir)

    @Slot()
    def abrir_dialogo_modo(self):
        self.dialogo = DialogoModo(self.modo_activo, self)
        self.dialogo.accepted.connect(self.aplicar_modo)
        self.dialogo.open()

    @Slot()
    def aplicar_modo(self):
        if self.dialogo is not None:
            # Solo se actualiza al aceptar
            self.modo_activo = self.dialogo.combo_modo.currentText()
            self.setWindowTitle(self.modo_activo + " activado")
            print("Modo aplicado: " + self.modo_activo)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaPrincipal()
    ventana.show()

    sys.exit(app.exec())