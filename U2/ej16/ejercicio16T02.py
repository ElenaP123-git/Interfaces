import getpass
import platform
import sys
from PySide6.QtCore import QTimer, Slot
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QStyle,
    QToolBar,
)


class VentanaBarraEstado(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Barra de estado y temporizadores — Actividad 16")
        self.resize(660, 320)
        self.setMinimumSize(480, 220)

        self.alternar_mensaje = False

        # Indicadores existentes en la barra de estado (se actualizan sin duplicar)
        self.indicador_so = QLabel("SO: —")
        self.statusBar().addWidget(self.indicador_so)

        usuario = getpass.getuser()
        self.indicador_usuario = QLabel("Usuario: " + usuario)
        self.statusBar().addPermanentWidget(self.indicador_usuario)

        # Iconos estándar
        icono_msg = self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxInformation)
        icono_limpiar = self.style().standardIcon(QStyle.StandardPixmap.SP_DialogDiscardButton)
        icono_so = self.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
        icono_stop = self.style().standardIcon(QStyle.StandardPixmap.SP_MediaStop)

        # Mostrar mensaje durante 3 segundos (3000 ms)
        self.accion_mensaje_3s = QAction(icono_msg, "&Mensaje 3s", self)
        self.accion_mensaje_3s.setToolTip("Muestra un mensaje temporal durante 3 segundos")
        self.accion_mensaje_3s.setStatusTip("Muestra un aviso temporal en la barra de estado")
        self.accion_mensaje_3s.triggered.connect(self.mostrar_mensaje_temporal)

        # Eliminar el mensaje temporal
        self.accion_limpiar = QAction(icono_limpiar, "&Limpiar mensaje", self)
        self.accion_limpiar.setToolTip("Borra el mensaje temporal actual")
        self.accion_limpiar.setStatusTip("Elimina el mensaje temporal de la barra de estado")
        self.accion_limpiar.triggered.connect(self.limpiar_mensaje_temporal)

        # Mostrar el nombre del sistema operativo
        self.accion_so = QAction(icono_so, "Sistema &Operativo", self)
        self.accion_so.setToolTip("Consulta y muestra el sistema operativo")
        self.accion_so.setStatusTip("Actualiza el indicador del sistema operativo")
        self.accion_so.triggered.connect(self.mostrar_sistema_operativo)

        # Acción para detener el temporizador
        self.accion_detener_timer = QAction(icono_stop, "&Detener temporizador", self)
        self.accion_detener_timer.setToolTip("Detiene el cambio periódico de mensajes")
        self.accion_detener_timer.setStatusTip("Detiene el QTimer")
        self.accion_detener_timer.triggered.connect(self.detener_temporizador)

        # Menú
        menu = self.menuBar().addMenu("&Estado")
        menu.addAction(self.accion_mensaje_3s)
        menu.addAction(self.accion_limpiar)
        menu.addAction(self.accion_so)
        menu.addSeparator()
        menu.addAction(self.accion_detener_timer)

        # Barra de herramientas
        barra = QToolBar("Barra de estado", self)
        barra.addAction(self.accion_mensaje_3s)
        barra.addAction(self.accion_limpiar)
        barra.addAction(self.accion_so)
        barra.addSeparator()
        barra.addAction(self.accion_detener_timer)
        self.addToolBar(barra)

        # QTimer para alternar entre dos mensajes
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.alternar_mensajes)
        self.temporizador.start(2500)

    @Slot()
    def mostrar_mensaje_temporal(self):
        self.statusBar().showMessage("Aviso temporal visible durante 3 segundos", 3000)

    @Slot()
    def limpiar_mensaje_temporal(self):
        self.statusBar().clearMessage()

    @Slot()
    def mostrar_sistema_operativo(self):
        nombre_so = platform.system()
        self.indicador_so.setText("SO: " + nombre_so)
        self.statusBar().showMessage("Sistema operativo detectado: " + nombre_so, 3000)

    @Slot()
    def alternar_mensajes(self):
        if self.alternar_mensaje:
            self.statusBar().showMessage("Estado: Aplicación lista para trabajar")
        else:
            self.statusBar().showMessage("Estado: Comprobando actividad en curso")
        self.alternar_mensaje = not self.alternar_mensaje

    @Slot()
    def detener_temporizador(self):
        if self.temporizador.isActive():
            self.temporizador.stop()
            self.accion_detener_timer.setEnabled(False)
            self.statusBar().showMessage("Temporizador detenido", 3000)
            print("Temporizador detenido.")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaBarraEstado()
    ventana.show()

    sys.exit(app.exec())