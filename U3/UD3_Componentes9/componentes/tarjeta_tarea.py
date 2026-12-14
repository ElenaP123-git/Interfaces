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
    """
    Componente visual para mostrar y gestionar una tarea.

    Muestra un título, una descripción, un estado y un botón
    para marcar la tarea como completada.

    Señales:
        tarea_completada(str): Se emite al completar la tarea
        y envía su título.
    """

    tarea_completada = Signal(str)

    def __init__(self, titulo: str, descripcion: str, estado: str = "Pendiente", parent=None):
        """
        Inicializa una tarjeta con los datos de una tarea.

        Args:
            titulo (str): Título de la tarea.
            descripcion (str): Descripción de la tarea.
            estado (str): Estado inicial. Por defecto, "Pendiente".
            parent (QWidget | None): Widget padre opcional. Por defecto, None.
        """
        super().__init__(parent)

        self.contenedor = QFrame(self)
        self.contenedor.setObjectName("tarjetaContenedor")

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

        layout_principal = QVBoxLayout(self)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.addWidget(self.contenedor)

        self.set_estado(estado)
        self.btn_completar.clicked.connect(self.marcar_completada)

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
        """
        Actualiza el título mostrado en la tarjeta.

        Args:
            titulo (str): Nuevo título de la tarea.
        """
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion: str):
        """
        Actualiza la descripción mostrada en la tarjeta.

        Args:
            descripcion (str): Nueva descripción de la tarea.
        """
        self.lbl_descripcion.setText(descripcion)

    def set_estado(self, estado: str):
        """
        Actualiza el estado de la tarea.

        El botón se desactiva si el estado es "Completada".

        Args:
            estado (str): Nuevo estado de la tarea.
        """
        self.lbl_estado.setText(estado)
        self.btn_completar.setEnabled(estado != "Completada")

    def set_texto_boton(self, texto: str):
        """
        Modifica el texto del botón de la tarjeta.

        Args:
            texto (str): Nuevo texto para el botón.
        """
        self.btn_completar.setText(texto)

    def marcar_completada(self):
        """
        Marca la tarea como completada, desactiva el botón y emite la señal.
        """
        self.set_estado("Completada")
        self.tarea_completada.emit(self.lbl_titulo.text())