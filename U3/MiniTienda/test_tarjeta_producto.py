
from componentes.tarjeta_producto import TarjetaProducto


def test_datos_iniciales(qtbot):
    """1. Comprueba que la tarjeta muestra el nombre y el precio iniciales."""
    tarjeta = TarjetaProducto("Teclado", "Teclado mecánico compacto", 49.99, stock=3)
    qtbot.addWidget(tarjeta)

    assert tarjeta.lbl_nombre.text() == "Teclado"
    assert tarjeta.lbl_precio.text() == "49,99 €"


def test_stock_por_defecto(qtbot):
    """2. Comprueba que si no se indica stock, el valor por defecto es 1."""
    tarjeta = TarjetaProducto("Ratón", "Ratón óptico", 19.50)
    qtbot.addWidget(tarjeta)

    assert tarjeta._stock == 1
    assert tarjeta.lbl_stock.text() == "Stock: 1"
    assert tarjeta.lbl_disponibilidad.text() == "Disponible"
    assert tarjeta.btn_anadir.isEnabled() is True


def test_cambio_precio(qtbot):
    """3. Comprueba que set_precio() actualiza el precio mostrado."""
    tarjeta = TarjetaProducto("Webcam", "Cámara Full HD", 39.90, stock=2)
    qtbot.addWidget(tarjeta)

    tarjeta.set_precio(54.95)

    assert tarjeta.lbl_precio.text() == "54,95 €"


def test_cambio_stock_agotado(qtbot):
    """4. Comprueba que set_stock(0) muestra «Agotado» y deshabilita el botón."""
    tarjeta = TarjetaProducto("Monitor", "Monitor 24 pulgadas", 149.00, stock=5)
    qtbot.addWidget(tarjeta)

    tarjeta.set_stock(0)

    assert tarjeta.lbl_stock.text() == "Stock: 0"
    assert tarjeta.lbl_disponibilidad.text() == "Agotado"
    assert tarjeta.btn_anadir.isEnabled() is False


def test_funcionamiento_boton_reduce_stock(qtbot):
    """5. Comprueba que pulsar el botón reduce el stock en una unidad."""
    tarjeta = TarjetaProducto("Altavoces", "Par estéreo", 24.99, stock=2)
    qtbot.addWidget(tarjeta)

    tarjeta.btn_anadir.click()

    assert tarjeta._stock == 1
    assert tarjeta.lbl_stock.text() == "Stock: 1"
    assert tarjeta.lbl_disponibilidad.text() == "Disponible"


def test_senal_producto_anadido(qtbot):
    """6. Comprueba que al añadir un producto se emite producto_anadido con su nombre."""
    tarjeta = TarjetaProducto("Micrófono", "USB de escritorio", 35.00, stock=1)
    qtbot.addWidget(tarjeta)

    with qtbot.waitSignal(tarjeta.producto_anadido, check_params_cb=lambda n: n == "Micrófono"):
        tarjeta.btn_anadir.click()

    assert tarjeta._stock == 0
    assert tarjeta.btn_anadir.isEnabled() is False


def test_producto_agotado_no_emite_senal(qtbot):
    """7. Comprueba que llamar a anadir_al_carrito() con stock 0 no cambia ni emite."""
    tarjeta = TarjetaProducto("SSD NVMe", "1 TB PCIe", 79.99, stock=0)
    qtbot.addWidget(tarjeta)

    with qtbot.assertNotEmitted(tarjeta.producto_anadido):
        tarjeta.anadir_al_carrito()

    assert tarjeta._stock == 0
    assert tarjeta.lbl_stock.text() == "Stock: 0"
    assert tarjeta.lbl_disponibilidad.text() == "Agotado"
