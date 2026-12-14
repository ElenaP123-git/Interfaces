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
from tarjeta_tarea import TarjetaTarea

total_completadas = 0
lbl_contador = None
lbl_mensaje = None


@Slot(str)
def mostrar_tarea_completada(titulo: str):
    global total_completadas
    total_completadas += 1
    lbl_contador.setText(f"Tareas completadas: {total_completadas}")
    lbl_mensaje.setText(f"Última tarea completada: {titulo}")


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        global lbl_contador, lbl_mensaje
        super().__init__()
        self.setWindowTitle("Gestor de Tareas - UD3")
        self.resize(420, 450)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        contenedor_lista = QWidget()
        layout_lista = QVBoxLayout(contenedor_lista)
        layout_lista.setContentsMargins(12, 12, 12, 12)
        layout_lista.setSpacing(10)

        datos_tareas = [
            ("Preparar examen", "Repasar señales, slots y ciclo de vida en PySide6."),
            ("Diseñar componente TarjetaTarea", "Agrupar etiquetas y botón en un layout vertical."),
            ("Aplicar estilos QSS", "Definir bordes redondeados, colores y efecto hover."),
            ("Implementar métodos públicos", "Añadir setters para título, descripción, estado y botón."),
            ("Integrar QScrollArea", "Permitir desplazamiento vertical cuando haya muchas tareas."),
            ("Probar señales y slots", "Conectar el evento clicked del botón a un método receptor."),
            ("Crear señales personalizadas", "Emitir una señal propia hacia la ventana principal."),
            ("Documentar cuaderno UD3", "Incluir capturas de pantalla y explicación técnica."),
        ]

        tarjetas = []
        for titulo, descripcion in datos_tareas:
            tarjeta = TarjetaTarea(titulo, descripcion)
            tarjeta.tarea_completada.connect(mostrar_tarea_completada)
            tarjetas.append(tarjeta)
            layout_lista.addWidget(tarjeta)

        # Ejemplo de cambio de título antes de mostrar la ventana (Comprobación práctica 2)
        tarjetas[0].set_titulo("Preparar examen UD3 (Actualizado)")

        layout_lista.addStretch()
        scroll_area.setWidget(contenedor_lista)

        # Pie de ventana con contador y última tarea completada
        widget_pie = QWidget()
        layout_pie = QVBoxLayout(widget_pie)
        layout_pie.setContentsMargins(12, 8, 12, 12)
        layout_pie.setSpacing(4)

        lbl_contador = QLabel(f"Tareas completadas: {total_completadas}")
        lbl_mensaje = QLabel("Todavía no se ha completado ninguna tarea")

        layout_pie.addWidget(lbl_contador)
        layout_pie.addWidget(lbl_mensaje)

        widget_central = QWidget()
        layout_principal = QVBoxLayout(widget_central)
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)
        layout_principal.addWidget(scroll_area)
        layout_principal.addWidget(widget_pie)

        self.setCentralWidget(widget_central)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())