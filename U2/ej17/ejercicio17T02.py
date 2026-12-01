import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QDockWidget,
    QLabel,
    QMainWindow,
    QStyle,
    QTextEdit,
    QToolBar,
)


class VentanaEspacioTrabajo(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Espacio de trabajo con paneles — Actividad 17")
        self.resize(780, 460)
        self.setMinimumSize(560, 340)

        # Widget central de QMainWindow
        self.area_central = QTextEdit()
        self.area_central.setPlaceholderText("Área principal de trabajo...")
        self.setCentralWidget(self.area_central)

        # Panel "Notas" a la izquierda: sin movimiento, cierre ni flotación
        self.dock_notas = QDockWidget("Notas", self)
        contenido_notas = QLabel("Notas rápidas del proyecto\n(Panel fijo)")
        contenido_notas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dock_notas.setWidget(contenido_notas)
        self.dock_notas.setFeatures(QDockWidget.DockWidgetFeature.NoDockWidgetFeatures)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea, self.dock_notas)

        # Panel "Estado" a la derecha: para moverse y convertirse en flotante
        self.dock_estado = QDockWidget("Estado", self)
        contenido_estado = QLabel("Estado del entorno:\nTodo en orden")
        contenido_estado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dock_estado.setWidget(contenido_estado)
        self.dock_estado.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
        )
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_estado)

        # Panel "Ayuda" en la parte inferior: permite moverse, flotar y cerrarse
        self.dock_ayuda = QDockWidget("Ayuda", self)
        contenido_ayuda = QLabel("Consejos y atajos útiles para trabajar en el espacio.")
        contenido_ayuda.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dock_ayuda.setWidget(contenido_ayuda)
        self.dock_ayuda.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.dock_ayuda)

        # Menú Ver con toggleViewAction() de cada panel
        menu_ver = self.menuBar().addMenu("&Ver")
        menu_ver.addAction(self.dock_notas.toggleViewAction())
        menu_ver.addAction(self.dock_estado.toggleViewAction())
        menu_ver.addAction(self.dock_ayuda.toggleViewAction())

        # Barra de herramientas con una acción
        icono_info = self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxInformation)
        self.accion_resumen = QAction(icono_info, "&Resumen de paneles", self)
        self.accion_resumen.setToolTip("Muestra un aviso en la barra de estado")
        self.accion_resumen.setStatusTip("Comprueba el estado del espacio de trabajo")
        self.accion_resumen.triggered.connect(self.mostrar_resumen)

        barra = QToolBar("Herramientas", self)
        barra.addAction(self.accion_resumen)
        self.addToolBar(barra)

        # Mensaje inicial en la barra de estado
        self.statusBar().showMessage("Espacio de trabajo preparado")

    @Slot()
    def mostrar_resumen(self):
        self.statusBar().showMessage("Espacio de trabajo preparado — Paneles activos", 3000)
        print("Acción de barra de herramientas ejecutada.")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaEspacioTrabajo()
    ventana.show()

    sys.exit(app.exec())