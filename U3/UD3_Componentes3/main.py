import sys
from PySide6.QtWidgets import (
    QApplication,
    QVBoxLayout,
    QWidget,
)
from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

# Ventana principal
ventana = QWidget()
ventana.setWindowTitle("Mis tareas")

layout = QVBoxLayout(ventana)

# Instancias del componente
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

# Añadir las tarjetas a la ventana
layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(440, 440)
ventana.show()

sys.exit(app.exec())