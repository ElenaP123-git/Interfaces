from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class TarjetaTarea(QWidget):
    def __init__(self, titulo, descripcion, estado="Pendiente"):
        super().__init__()

        # Widgets con los datos recibidos
        self.lbl_titulo = QLabel(titulo)
        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setWordWrap(True)
        self.lbl_estado = QLabel(estado)
        self.btn_completar = QPushButton("Completar tarea")

        # Componente y sus widgets para QSS
        self.setObjectName("tarjetaTarea")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.lbl_titulo.setObjectName("titulo")
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_estado.setObjectName("estado")
        self.btn_completar.setObjectName("botonCompletar")

        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_completar)

        layout_principal = QVBoxLayout()
        layout_principal.setContentsMargins(20, 20, 20, 20)
        layout_principal.setSpacing(10)
        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addLayout(layout_inferior)

        self.setLayout(layout_principal)

        # Hoja de estilos QSS del componente
        self.setStyleSheet("""
            QWidget#tarjetaTarea {
                background-color: white;
                border: 1px solid #cccccc;
                border-radius: 15px;
            }

            QLabel#titulo {
                font-size: 18px;
                font-weight: bold;
                color: #222222;
            }

            QLabel#descripcion {
                font-size: 13px;
                color: #555555;
            }

            QLabel#estado {
                font-size: 12px;
                color: #b45309;
            }

            QPushButton#botonCompletar {
                background-color: #16a34a;
                color: white;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }

            QPushButton#botonCompletar:hover {
                background-color: #15803d;
            }

            QPushButton#botonCompletar:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)

    def set_texto_boton(self, texto):
        self.btn_completar.setText(texto)