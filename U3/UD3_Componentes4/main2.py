import sys
from PySide6.QtWidgets import (
    QApplication,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)
from tarjeta_tarea2 import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Lista de tareas — Actividad integradora")
ventana.resize(420, 450)

layout_ventana = QVBoxLayout(ventana)
layout_ventana.setContentsMargins(0, 0, 0, 0)

contenedor_tareas = QWidget()
layout_tareas = QVBoxLayout(contenedor_tareas)
layout_tareas.setContentsMargins(12, 12, 12, 12)
layout_tareas.setSpacing(12)

tarjetas = [
    TarjetaTarea(
        "Configurar entorno Git",
        "Revisar ramas y sincronizar cambios del repositorio.",
    ),
    TarjetaTarea(
        "Diseñar esquema base de datos",
        "Definir entidades principales y relaciones.",
        "En progreso",
    ),
    TarjetaTarea(
        "Redactar documentación inicial",
        "Preparar la guía de instalación del proyecto.",
        "Completada",
    ),
    TarjetaTarea(
        "Crear componentes visuales",
        "Comprobar el diseño y los márgenes de cada tarjeta.",
    ),
    TarjetaTarea(
        "Revisar pruebas unitarias",
        "Comprobar casos de prueba en los módulos principales.",
        "En progreso",
    ),
    TarjetaTarea(
        "Optimizar estilos QSS",
        "Unificar bordes, colores y estados visuales.",
    ),
    TarjetaTarea(
        "Preparar demo del sprint",
        "Verificar el flujo completo antes de la exposición.",
        "Completada",
    ),
    TarjetaTarea(
        "Empaquetar versión final",
        "Comprobar archivos y estructura antes de entregar.",
    ),
]

for tarjeta in tarjetas:
    layout_tareas.addWidget(tarjeta)

tarjetas[0].set_titulo("Configurar entorno Git y ramas")
tarjetas[1].set_estado("Completada")
tarjetas[2].set_texto_boton("Ver detalle")

area_desplazamiento = QScrollArea()
area_desplazamiento.setWidget(contenedor_tareas)
area_desplazamiento.setWidgetResizable(True)

layout_ventana.addWidget(area_desplazamiento)

ventana.show()

sys.exit(app.exec())