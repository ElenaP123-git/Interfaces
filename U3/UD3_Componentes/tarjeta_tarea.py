from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class TarjetaTarea(QWidget):
    def __init__(self):
        super().__init__()

        # Widgets
        self.lbl_titulo = QLabel("Estudiar Python")
        self.lbl_descripcion = QLabel("Repasar las clases y los objetos")
        self.lbl_descripcion.setWordWrap(True)
        self.lbl_estado = QLabel("Pendiente")
        self.btn_completar = QPushButton("Completar tarea")

        # Estado a la izquierda y el botón a la derecha
        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_completar)

        # Contenido de la tarjeta en vertical
        layout_principal = QVBoxLayout()
        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addLayout(layout_inferior)

        self.setLayout(layout_principal)