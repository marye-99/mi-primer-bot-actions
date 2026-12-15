import pytest
from main import obtener_precio_btc, obtener_clima


def test_precio_bitcoin(monkeypatch):
    class Respuesta:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "bitcoin": {"usd": 45000},
                "ethereum": {"usd": 1400}
            }

    monkeypatch.setattr(
        "main.requests.get",
        lambda *args, **kwargs: Respuesta()
    )

    btc, eth = obtener_precio_btc()

    assert btc == 45000
    assert btc > 0


def test_precio_ethereum(monkeypatch):
    class Respuesta:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "bitcoin": {"usd": 45000},
                "ethereum": {"usd": 1400}
            }

    monkeypatch.setattr(
        "main.requests.get",
        lambda *args, **kwargs: Respuesta()
    )

    btc, eth = obtener_precio_btc()

    assert eth == 1400
    assert eth > 0


def test_api_key_ausente(monkeypatch):
    monkeypatch.delenv("MI_CLAVE", raising=False)

    with pytest.raises(ValueError):
        obtener_clima()


def test_datos_clima(monkeypatch):
    monkeypatch.setenv("MI_CLAVE", "clave-de-prueba")

    class Respuesta:
        status_code = 200

        def json(self):
            return {
                "main": {
                    "temp": 28.5,
                    "humidity": 70,
                    "feels_like": 31.0
                },
                "weather": [
                    {"description": "algo de nubes"}
                ]
            }

    monkeypatch.setattr(
        "main.requests.get",
        lambda *args, **kwargs: Respuesta()
    )

    temperatura, humedad, descripcion, sensacion = obtener_clima()

    assert temperatura == 28.5
    assert 0 <= humedad <= 100
    assert isinstance(descripcion, str)
    assert sensacion == 31.0
