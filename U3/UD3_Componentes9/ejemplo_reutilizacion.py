import sys
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget
from componentes.tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Plan de estudio")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Estudiar Python",
    "Repasar clases y objetos"
)

tarea2 = TarjetaTarea(
    "Practicar PySide6",
    "Crear una interfaz con widgets"
)

tarea3 = TarjetaTarea(
    "Preparar entrega UD3",
    "Revisar pruebas con pytest y documentación del paquete"
)
tarea3.set_texto_boton("Marcar entregada")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(420, 420)
ventana.show()

sys.exit(app.exec())