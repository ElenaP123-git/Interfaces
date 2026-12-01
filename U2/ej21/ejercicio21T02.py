import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QVBoxLayout,
)


class Login(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Acceso de prueba")
        self.resize(340, 150)
        self.setMinimumSize(280, 130)

        layout = QVBoxLayout(self)

        # QFormLayout para organizar campos de usuario y contraseña
        formulario = QFormLayout()

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("Introduce 'admin'")

        # Contraseña con QLineEdit.EchoMode.Password
        self.clave = QLineEdit()
        self.clave.setEchoMode(QLineEdit.EchoMode.Password)
        self.clave.setPlaceholderText("Introduce la contraseña")

        formulario.addRow("&Usuario:", self.usuario)
        formulario.addRow("&Contraseña:", self.clave)

        layout.addLayout(formulario)

        # Botones «
        # "Aceptar" y "Cancelar" con QDialogButtonBox
        botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        botones.button(QDialogButtonBox.StandardButton.Ok).setText("Aceptar")
        botones.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")

        botones.accepted.connect(self.validar)
        botones.rejected.connect(self.reject)

        layout.addWidget(botones)

    @Slot()
    def validar(self):
        usuario_introducido = self.usuario.text().strip()
        clave_introducida = self.clave.text()

        # Acceso con usuario 'admin' y contraseña 'admin'
        if usuario_introducido == "admin" and clave_introducida == "admin":
            self.accept()
        else:
            # Advertencia, borrar contraseña, devolver foco y mantener abierto
            QMessageBox.warning(
                self,
                "Acceso denegado",
                "Usuario o contraseña incorrectos. Inténtalo de nuevo.",
            )
            self.clave.clear()
            self.clave.setFocus()


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Aplicación principal — Acceso concedido")
        self.resize(700, 420)

        etiqueta = QLabel("Bienvenido/a. Has iniciado sesión como 'admin'.")
        self.setCentralWidget(etiqueta)


def ejecutar_con_exec(app):
    app.setQuitOnLastWindowClosed(False)

    login = Login()
    resultado = login.exec()

    if resultado == QDialog.DialogCode.Accepted:
        app.setQuitOnLastWindowClosed(True)
        ventana = VentanaPrincipal()
        ventana.showMaximized()
        return app.exec()

    return 0

# AMPLIACIÓN
class GestorAccesoOpen:
    def __init__(self, app):
        self.app = app
        self.ventana_principal = None
        self.login = Login()

        self.login.accepted.connect(self.al_aceptar)
        self.login.rejected.connect(self.al_cancelar)

    def iniciar(self):
        self.app.setQuitOnLastWindowClosed(False)
        self.login.open()

    @Slot()
    def al_aceptar(self):
        self.app.setQuitOnLastWindowClosed(True)
        self.ventana_principal = VentanaPrincipal()
        self.ventana_principal.showMaximized()

    @Slot()
    def al_cancelar(self):
        self.app.quit()


def ejecutar_con_open(app):
    gestor = GestorAccesoOpen(app)
    gestor.iniciar()
    return app.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    sys.exit(ejecutar_con_exec(app))
    # sys.exit(ejecutar_con_open(app))