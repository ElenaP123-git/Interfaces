import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from componentes.tarjeta_tarea import TarjetaTarea


class TaskBoardWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TaskBoard – Gestor de tareas")
        self.resize(450, 500)

        datos_tareas = [
            ("Revisar incidencias de soporte", "Clasificar tickets abiertos por prioridad.", "Pendiente"),
            ("Preparar demo del sprint", "Comprobar flujo de registro y panel de equipo.", "En progreso"),
            ("Configurar repositorio y ramas", "Validar reglas de revisión de Pull Requests.", "Completada"),
            ("Redactar guía de despliegue", "Documentar pasos para entorno de pruebas.", "Pendiente"),
            ("Optimizar consultas de listado", "Revisar tiempos de carga en vista de tareas.", "En progreso"),
            ("Actualizar documentación API", "Añadir ejemplos de respuesta y códigos de error.", "Pendiente"),
            ("Verificar pruebas de interfaz", "Comprobar casos de estado y botones en tarjetas.", "Pendiente"),
        ]

        self.total_tareas = len(datos_tareas)
        self.completadas = sum(1 for _, _, estado in datos_tareas if estado == "Completada")

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        contenedor_lista = QWidget()
        layout_lista = QVBoxLayout(contenedor_lista)
        layout_lista.setContentsMargins(12, 12, 12, 12)
        layout_lista.setSpacing(10)

        for titulo, descripcion, estado in datos_tareas:
            tarjeta = TarjetaTarea(titulo, descripcion, estado)
            tarjeta.tarea_completada.connect(self.on_tarea_completada)
            layout_lista.addWidget(tarjeta)

        layout_lista.addStretch()
        scroll_area.setWidget(contenedor_lista)

        widget_pie = QWidget()
        layout_pie = QVBoxLayout(widget_pie)
        layout_pie.setContentsMargins(12, 8, 12, 12)
        layout_pie.setSpacing(4)

        self.lbl_contador = QLabel(f"Tareas completadas: {self.completadas} de {self.total_tareas}")
        self.lbl_ultima = QLabel("Última tarea completada: Ninguna")

        layout_pie.addWidget(self.lbl_contador)
        layout_pie.addWidget(self.lbl_ultima)

        widget_central = QWidget()
        layout_principal = QVBoxLayout(widget_central)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)
        layout_principal.addWidget(scroll_area)
        layout_principal.addWidget(widget_pie)

        self.setCentralWidget(widget_central)

    @Slot(str)
    def on_tarea_completada(self, titulo: str):
        self.completadas += 1
        self.lbl_contador.setText(f"Tareas completadas: {self.completadas} de {self.total_tareas}")
        self.lbl_ultima.setText(f"Última tarea completada: {titulo}")


def main():
    app = QApplication(sys.argv)
    ventana = TaskBoardWindow()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()