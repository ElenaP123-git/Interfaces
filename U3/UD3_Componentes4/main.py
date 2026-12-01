import sys
from PySide6.QtWidgets import (
    QApplication,
    QVBoxLayout,
    QWidget,
)
from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Preparar presentación",
    "Crear las diapositivas del proyecto.",
)

tarea2 = TarjetaTarea(
    "Revisar documentación",
    "Comprobar los documentos antes de entregar.",
    "Completada",
)
tarea2.set_texto_boton("Revisar tarea")

tarea3 = TarjetaTarea(
    "Preparar examen",
    "Resolver los ejercicios de repaso",
    "En progreso",
)

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(440, 440)
ventana.show()

sys.exit(app.exec())