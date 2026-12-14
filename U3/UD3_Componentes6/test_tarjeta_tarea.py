from tarjeta_tarea import TarjetaTarea


def test_titulo_inicial(qtbot):
    tarjeta = TarjetaTarea(
        "Estudiar Python",
        "Repasar las clases y los objetos"
    )

    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_titulo.text() == "Estudiar Python"