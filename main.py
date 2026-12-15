import os
import requests
from datetime import datetime, timezone


# Consultar API de criptomonedas
def obtener_precio_btc():
    url = "https://api.coingecko.com/api/v3/simple/price"

    parametros = {
        "ids": "bitcoin,ethereum",
        "vs_currencies": "usd"
    }

    respuesta = requests.get(url, params=parametros, timeout=10)
    respuesta.raise_for_status()

    datos = respuesta.json()

    btc = datos["bitcoin"]["usd"]
    eth = datos["ethereum"]["usd"]

    return btc, eth


# Consultar API del clima
def obtener_clima():
    api_key = os.getenv("MI_CLAVE")

    if not api_key:
        raise ValueError("No se encontro la variable MI_CLAVE")

    url = "https://api.openweathermap.org/data/2.5/weather"

    parametros = {
        "lat": -12.0464,
        "lon": -77.0428,
        "appid": api_key,
        "units": "metric",
        "lang": "es"
    }

    try:
        respuesta = requests.get(
            url, params=parametros, timeout=10
        )
    except requests.RequestException:
        raise RuntimeError("Error de conexion con OpenWeatherMap") from None

    if respuesta.status_code != 200:
        raise RuntimeError(
            f"Error de OpenWeatherMap: HTTP {respuesta.status_code}"
        )

    datos = respuesta.json()

    temperatura = datos["main"]["temp"]
    humedad = datos["main"]["humidity"]
    descripcion = datos["weather"][0]["description"]
    sensacion = datos["main"]["feels_like"]

    return temperatura, humedad, descripcion, sensacion


# Generar reporte automatico
def actualizar_readme():
    btc, eth = obtener_precio_btc()

    temperatura, humedad, descripcion, sensacion = obtener_clima()

    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    contenido = f"""# Monitor Automatico de Criptomonedas y Clima

Este repositorio se actualiza **automaticamente** usando **GitHub Actions** y Python.

## Cotizacion de criptomonedas

| Criptomoneda | Precio USD |
|---|---:|
| Bitcoin (BTC) | ${btc:,.2f} |
| Ethereum (ETH) | ${eth:,.2f} |

## Clima actual - Lima, Peru

| Indicador | Valor |
|---|---|
| Temperatura | {temperatura} °C |
| Sensacion termica | {sensacion} °C |
| Humedad | {humedad}% |
| Condicion climatica | {descripcion.capitalize()} |

## Fuentes de informacion

- CoinGecko API
- OpenWeatherMap API

---

*Ultima actualizacion automatica: {ahora}*
"""

    with open("README.md", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    print("README.md actualizado correctamente.")


if __name__ == "__main__":
    actualizar_readme()
