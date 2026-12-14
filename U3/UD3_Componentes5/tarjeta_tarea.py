from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class TarjetaTarea(QWidget):
    # Señal personalizada declarada como atributo de clase
    tarea_completada = Signal(str)

    def __init__(self, titulo: str, descripcion: str, estado: str = "Pendiente", parent=None):
        super().__init__(parent)

        self.contenedor = QFrame(self)
        self.contenedor.setObjectName("tarjetaContenedor")

        # Cuatro widgets previstos
        self.lbl_titulo = QLabel(titulo)
        self.lbl_titulo.setObjectName("titulo")
        self.lbl_titulo.setWordWrap(True)

        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_descripcion.setWordWrap(True)

        self.lbl_estado = QLabel(estado)
        self.lbl_estado.setObjectName("estado")

        self.btn_completar = QPushButton("Completar tarea")
        self.btn_completar.setObjectName("btnCompletar")
        self.btn_completar.setCursor(Qt.CursorShape.PointingHandCursor)

        # Layout interno de la tarjeta
        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_completar)

        layout_tarjeta = QVBoxLayout(self.contenedor)
        layout_tarjeta.setContentsMargins(14, 12, 14, 12)
        layout_tarjeta.setSpacing(6)
        layout_tarjeta.addWidget(self.lbl_titulo)
        layout_tarjeta.addWidget(self.lbl_descripcion)
        layout_tarjeta.addLayout(layout_inferior)

        # Layout raíz del componente
        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.addWidget(self.contenedor)

        # Configuración inicial de estado y conexión del botón
        self.set_estado(estado)
        self.btn_completar.clicked.connect(self.marcar_completada)

        # Estilos QSS específicos del componente
        self.setStyleSheet("""
            QFrame#tarjetaContenedor {
                background-color: #FFFFFF;
                border: 1px solid #D0D7DE;
                border-radius: 10px;
            }
            QFrame#tarjetaContenedor:hover {
                border: 1px solid #0969DA;
                background-color: #F8FAFC;
            }
            QLabel#titulo {
                font-size: 15px;
                font-weight: bold;
                color: #1F2328;
            }
            QLabel#descripcion {
                font-size: 13px;
                color: #57606A;
            }
            QLabel#estado {
                font-size: 12px;
                font-weight: bold;
                color: #0969DA;
                background-color: #DDF4FF;
                padding: 3px 8px;
                border-radius: 6px;
            }
            QPushButton#btnCompletar {
                background-color: #2DA44E;
                color: #FFFFFF;
                border: none;
                border-radius: 6px;
                padding: 6px 12px;
                font-weight: bold;
            }
            QPushButton#btnCompletar:hover {
                background-color: #2C974B;
            }
            QPushButton#btnCompletar:disabled {
                background-color: #8C959F;
                color: #F6F8FA;
            }
        """)

    def set_titulo(self, titulo: str):
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion: str):
        self.lbl_descripcion.setText(descripcion)

    def set_estado(self, estado: str):
        self.lbl_estado.setText(estado)
        self.btn_completar.setEnabled(estado != "Completada")

    def set_texto_boton(self, texto: str):
        self.btn_completar.setText(texto)

    def marcar_completada(self):
        self.set_estado("Completada")
        self.tarea_completada.emit(self.lbl_titulo.text())