import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QStyle,
    QToolBar,
)


class VentanaAccionesSincronizadas(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Acciones sincronizadas — Actividad 15")
        self.resize(620, 320)
        self.setMinimumSize(450, 220)

        self.contador_titulos = 1

        icono_mensaje = self.style().standardIcon(QStyle.StandardPixmap.SP_MessageBoxInformation)
        icono_titulo = self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView)
        icono_desactivar = self.style().standardIcon(QStyle.StandardPixmap.SP_BrowserStop)
        icono_reactivar = self.style().standardIcon(QStyle.StandardPixmap.SP_BrowserReload)

        # Mostrar mensaje
        self.accion_mensaje = QAction(icono_mensaje, "&Mostrar mensaje", self)
        self.accion_mensaje.setShortcut(QKeySequence("Ctrl+M"))
        self.accion_mensaje.setToolTip("Muestra un mensaje en la consola")
        self.accion_mensaje.setStatusTip("Imprime un texto de prueba en la consola")
        self.accion_mensaje.setWhatsThis("Ejecuta una acción de prueba que escribe un mensaje en consola.")
        self.accion_mensaje.triggered.connect(self.mostrar_mensaje)

        # Cambiar título
        self.accion_titulo = QAction(icono_titulo, "&Cambiar título", self)
        self.accion_titulo.setShortcut(QKeySequence("Ctrl+L"))
        self.accion_titulo.setToolTip("Cambia el título de la ventana")
        self.accion_titulo.setStatusTip("Actualiza el título principal de la aplicación")
        self.accion_titulo.setWhatsThis("Modifica el título de la ventana añadiendo un número incremental.")
        self.accion_titulo.triggered.connect(self.cambiar_titulo)

        # Desactivar acciones
        self.accion_desactivar = QAction(icono_desactivar, "&Desactivar acciones", self)
        self.accion_desactivar.setShortcut(QKeySequence("Ctrl+D"))
        self.accion_desactivar.setToolTip("Deshabilita «Mostrar mensaje» y «Cambiar título»")
        self.accion_desactivar.setStatusTip("Bloquea las dos primeras acciones en menú, barra y atajos")
        self.accion_desactivar.setWhatsThis("Desactiva las acciones de mostrar mensaje y cambiar título.")
        self.accion_desactivar.triggered.connect(self.desactivar_acciones)

        # Reactivar acciones
        self.accion_reactivar = QAction(icono_reactivar, "&Reactivar acciones", self)
        self.accion_reactivar.setShortcut(QKeySequence("Ctrl+R"))
        self.accion_reactivar.setToolTip("Vuelve a habilitar las acciones desactivadas")
        self.accion_reactivar.setStatusTip("Reactiva «Mostrar mensaje» y «Cambiar título»")
        self.accion_reactivar.setWhatsThis("Vuelve a habilitar las dos primeras acciones.")
        self.accion_reactivar.triggered.connect(self.reactivar_acciones)

        # Incorporar las cuatro acciones al menú
        menu_acciones = self.menuBar().addMenu("&Acciones")
        menu_acciones.addAction(self.accion_mensaje)
        menu_acciones.addAction(self.accion_titulo)
        menu_acciones.addSeparator()
        menu_acciones.addAction(self.accion_desactivar)
        menu_acciones.addAction(self.accion_reactivar)

        # Incorporar las mismas acciones a la barra de herramientas
        barra = QToolBar("Barra principal", self)
        barra.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)
        barra.addAction(self.accion_mensaje)
        barra.addAction(self.accion_titulo)
        barra.addSeparator()
        barra.addAction(self.accion_desactivar)
        barra.addAction(self.accion_reactivar)
        self.addToolBar(barra)

        # Barra de estado inicial para mostrar los statusTip
        self.statusBar().showMessage("Listo")

    @Slot()
    def mostrar_mensaje(self):
        print("Mensaje ejecutado desde la acción sincronizada.")

    @Slot()
    def cambiar_titulo(self):
        nuevo_titulo = "Ventana actualizada #" + str(self.contador_titulos)
        self.setWindowTitle(nuevo_titulo)
        print("Nuevo título: " + nuevo_titulo)
        self.contador_titulos = self.contador_titulos + 1

    @Slot()
    def desactivar_acciones(self):
        self.accion_mensaje.setEnabled(False)
        self.accion_titulo.setEnabled(False)
        print("Acciones «Mostrar mensaje» y «Cambiar título» desactivadas.")

    @Slot()
    def reactivar_acciones(self):
        self.accion_mensaje.setEnabled(True)
        self.accion_titulo.setEnabled(True)
        print("Acciones «Mostrar mensaje» y «Cambiar título» reactivadas.")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaAccionesSincronizadas()
    ventana.show()

    sys.exit(app.exec())