def test_crear_historial(tmp_path):
    import csv
    from main import guardar_historial

    ruta = tmp_path / "historial.csv"

    guardar_historial(
        "2026-12-15 12:00:00 UTC",
        45000,
        1400,
        28.5,
        70,
        "algo de nubes",
        31.0,
        ruta=ruta
    )

    assert ruta.exists()

    with open(ruta, encoding="utf-8") as archivo:
        filas = list(csv.reader(archivo))

    assert len(filas) == 2
    assert filas[0][0] == "fecha_utc"
    assert filas[1][1] == "45000"


def test_acumular_historial(tmp_path):
    import csv
    from main import guardar_historial

    ruta = tmp_path / "historial.csv"

    guardar_historial(
        "2026-12-15 12:00:00 UTC",
        45000, 1400, 28.5,
        70, "algo de nubes", 31.0,
        ruta=ruta
    )

    guardar_historial(
        "2026-12-16 12:00:00 UTC",
        46000, 1450, 29.0,
        75, "soleado", 32.0,
        ruta=ruta
    )

    with open(ruta, encoding="utf-8") as archivo:
        filas = list(csv.reader(archivo))

    assert len(filas) == 3
    assert filas[1][1] == "45000"
    assert filas[2][1] == "46000"
