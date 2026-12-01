import sys
from pathlib import Path
from PySide6.QtCore import Slot
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QApplication,
    QColorDialog,
    QFileDialog,
    QFontDialog,
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class VentanaEditorPreferencias(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ruta_actual = None
        self.cambios_pendientes = False
        self.color_fondo = "#ffffff"
        self.color_texto = "#111111"

        self.resize(740, 440)
        self.setMinimumSize(520, 300)
        self.actualizar_titulo()

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setSpacing(10)
        layout.setContentsMargins(12, 12, 12, 12)

        fila_botones = QHBoxLayout()
        fila_botones.setSpacing(8)

        self.btn_abrir = QPushButton("Abrir")
        self.btn_guardar = QPushButton("Guardar")
        self.btn_fondo = QPushButton("Color de fondo")
        self.btn_fuente = QPushButton("Fuente")

        self.btn_abrir.clicked.connect(self.abrir_archivo)
        self.btn_guardar.clicked.connect(self.guardar_archivo)
        self.btn_fondo.clicked.connect(self.cambiar_color_fondo)
        self.btn_fuente.clicked.connect(self.cambiar_fuente)

        fila_botones.addWidget(self.btn_abrir)
        fila_botones.addWidget(self.btn_guardar)
        fila_botones.addWidget(self.btn_fondo)
        fila_botones.addWidget(self.btn_fuente)
        fila_botones.addStretch()

        self.editor = QTextEdit()
        self.editor.setAcceptRichText(False)
        self.editor.setPlaceholderText("Escribe o abre un archivo de texto (.txt)...")
        self.aplicar_estilo_editor()
        self.editor.textChanged.connect(self.marcar_modificado)

        layout.addLayout(fila_botones)
        layout.addWidget(self.editor)

        self.setCentralWidget(central)
        self.statusBar().showMessage("Listo")

    def aplicar_estilo_editor(self):
        estilo = (
            "QTextEdit { background-color: "
            + self.color_fondo
            + "; color: "
            + self.color_texto
            + "; }"
        )
        self.editor.setStyleSheet(estilo)

    def actualizar_titulo(self):
        if self.ruta_actual:
            nombre_archivo = Path(self.ruta_actual).name
        else:
            nombre_archivo = "Sin archivo"

        marca = " *" if self.cambios_pendientes else ""
        self.setWindowTitle("Editor con preferencias — " + nombre_archivo + marca)

    @Slot()
    def marcar_modificado(self):
        if not self.cambios_pendientes:
            self.cambios_pendientes = True
            self.actualizar_titulo()

    @Slot()
    def abrir_archivo(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self,
            "Abrir archivo de texto",
            "",
            "Archivos de texto (*.txt);;Todos los archivos (*)",
        )

        if ruta:
            contenido = Path(ruta).read_text(encoding="utf-8")
            self.editor.blockSignals(True)
            self.editor.setPlainText(contenido)
            self.editor.blockSignals(False)

            self.ruta_actual = ruta
            self.cambios_pendientes = False
            self.actualizar_titulo()
            self.statusBar().showMessage("Archivo abierto: " + Path(ruta).name, 3000)

    @Slot()
    def guardar_archivo(self):
        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar archivo de texto",
            self.ruta_actual if self.ruta_actual else "",
            "Archivos de texto (*.txt);;Todos los archivos (*)",
        )

        if ruta:
            Path(ruta).write_text(self.editor.toPlainText(), encoding="utf-8")
            self.ruta_actual = ruta
            self.cambios_pendientes = False
            self.actualizar_titulo()
            self.statusBar().showMessage("Archivo guardado correctamente", 3000)

    @Slot()
    def cambiar_color_fondo(self):
        color = QColorDialog.getColor(QColor(self.color_fondo), self, "Seleccionar color de fondo")

        if color.isValid():
            self.color_fondo = color.name()
            # Ajustar color de texto
            if color.lightness() < 128:
                self.color_texto = "#f5f5f5"
            else:
                self.color_texto = "#111111"
            self.aplicar_estilo_editor()
            self.statusBar().showMessage("Color de fondo actualizado: " + self.color_fondo, 3000)

    @Slot()
    def cambiar_fuente(self):
        aceptado, fuente = QFontDialog.getFont(self.editor.font(), self, "Seleccionar fuente")

        if aceptado:
            self.editor.setFont(fuente)
            self.statusBar().showMessage("Fuente actualizada: " + fuente.family(), 3000)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaEditorPreferencias()
    ventana.show()

    sys.exit(app.exec())