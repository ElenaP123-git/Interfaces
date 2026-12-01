import sys
from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QStackedLayout,
    QVBoxLayout,
    QWidget,
    QLabel,
)


class VentanaGestionProyectos(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de proyectos")
        self.resize(680, 360)
        self.setMinimumSize(500, 260)

        # QWidget como contenedor central
        central = QWidget()

        # QHBoxLayout para dividir la ventana en dos zonas (izquierda y derecha)
        layout_principal = QHBoxLayout(central)
        layout_principal.setSpacing(16)
        layout_principal.setContentsMargins(16, 16, 16, 16)

        # ZONA IZQUIERDA: Navegación vertical (QVBoxLayout) 
        panel_izquierdo = QWidget()
        layout_izquierdo = QVBoxLayout(panel_izquierdo)
        layout_izquierdo.setSpacing(8)
        layout_izquierdo.setContentsMargins(0, 0, 0, 0)

        self.btn_proyectos = QPushButton("Proyectos")
        self.btn_usuarios = QPushButton("Usuarios")
        self.btn_configuracion = QPushButton("Configuración")

        layout_izquierdo.addWidget(self.btn_proyectos)
        layout_izquierdo.addWidget(self.btn_usuarios)
        layout_izquierdo.addWidget(self.btn_configuracion)
        layout_izquierdo.addStretch()

        # ZONA DERECHA: Formulario + fila de botones abajo a la derecha 
        panel_derecho = QWidget()
        layout_derecho = QVBoxLayout(panel_derecho)
        layout_derecho.setContentsMargins(0, 0, 0, 0)

        # 5. Formulario con QFormLayout
        formulario = QFormLayout()
        formulario.setSpacing(10)

        self.campo_nombre = QLineEdit()
        self.campo_nombre.setPlaceholderText("Ej. Plataforma de incidencias")

        self.campo_responsable = QLineEdit()
        self.campo_responsable.setPlaceholderText("Nombre del responsable")

        formulario.addRow("&Nombre del proyecto:", self.campo_nombre)
        formulario.addRow("&Responsable:", self.campo_responsable)

        layout_derecho.addLayout(formulario)

        layout_derecho.addStretch()

        fila_botones = QHBoxLayout()
        fila_botones.setSpacing(8)
        fila_botones.addStretch()

        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_guardar = QPushButton("Guardar")

        fila_botones.addWidget(self.btn_cancelar)
        fila_botones.addWidget(self.btn_guardar)

        layout_derecho.addLayout(fila_botones)

        layout_principal.addWidget(panel_izquierdo, 1)
        layout_principal.addWidget(panel_derecho, 3)

        self.setCentralWidget(central)

# AMPLIACIÓN
class VentanaGestionConPaginas(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestión de proyectos (Con páginas)")
        self.resize(700, 380)
        self.setMinimumSize(520, 280)

        central = QWidget()
        layout_principal = QHBoxLayout(central)
        layout_principal.setSpacing(16)
        layout_principal.setContentsMargins(16, 16, 16, 16)

        # Navegación izquierda
        layout_izquierdo = QVBoxLayout()
        layout_izquierdo.setSpacing(8)

        btn_proyectos = QPushButton("Proyectos")
        btn_usuarios = QPushButton("Usuarios")
        btn_configuracion = QPushButton("Configuración")

        layout_izquierdo.addWidget(btn_proyectos)
        layout_izquierdo.addWidget(btn_usuarios)
        layout_izquierdo.addWidget(btn_configuracion)
        layout_izquierdo.addStretch()

        # Pila de páginas a la derecha
        pila = QStackedLayout()

        # Página 0: Formulario de proyecto + botones
        pagina_proyectos = QWidget()
        layout_proy = QVBoxLayout(pagina_proyectos)
        layout_proy.setContentsMargins(0, 0, 0, 0)

        form = QFormLayout()
        form.addRow("&Nombre del proyecto:", QLineEdit())
        form.addRow("&Responsable:", QLineEdit())
        layout_proy.addLayout(form)
        layout_proy.addStretch()

        fila_btn = QHBoxLayout()
        fila_btn.addStretch()
        fila_btn.addWidget(QPushButton("Cancelar"))
        fila_btn.addWidget(QPushButton("Guardar"))
        layout_proy.addLayout(fila_btn)

        # Página 1: Usuarios
        pagina_usuarios = QWidget()
        layout_usr = QVBoxLayout(pagina_usuarios)
        layout_usr.addWidget(QLabel("Sección de gestión de usuarios"))
        layout_usr.addStretch()

        # Página 2: Configuración
        pagina_config = QWidget()
        layout_cfg = QVBoxLayout(pagina_config)
        layout_cfg.addWidget(QLabel("Sección de configuración del sistema"))
        layout_cfg.addStretch()

        pila.addWidget(pagina_proyectos)
        pila.addWidget(pagina_usuarios)
        pila.addWidget(pagina_config)

        btn_proyectos.clicked.connect(lambda: pila.setCurrentIndex(0))
        btn_usuarios.clicked.connect(lambda: pila.setCurrentIndex(1))
        btn_configuracion.clicked.connect(lambda: pila.setCurrentIndex(2))

        layout_principal.addLayout(layout_izquierdo, 1)
        layout_principal.addLayout(pila, 3)

        self.setCentralWidget(central)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = VentanaGestionProyectos()
    # ventana = VentanaGestionConPaginas()

    ventana.show()
    sys.exit(app.exec())