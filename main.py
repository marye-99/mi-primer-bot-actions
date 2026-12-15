import os
import csv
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
        raise RuntimeError(
            "Error de conexion con OpenWeatherMap"
        ) from None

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


# Guardar historial de datos
def guardar_historial(
    fecha, btc, eth, temperatura,
    humedad, descripcion, sensacion,
    ruta="historial.csv"
):
    tiene_datos = os.path.exists(ruta) and os.path.getsize(ruta) > 0

    with open(ruta, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)

        if not tiene_datos:
            escritor.writerow([
                "fecha_utc",
                "bitcoin_usd",
                "ethereum_usd",
                "temperatura_c",
                "humedad_pct",
                "condicion_climatica",
                "sensacion_termica_c"
            ])

        escritor.writerow([
            fecha,
            btc,
            eth,
            temperatura,
            humedad,
            descripcion,
            sensacion
        ])

    print("Registro guardado en historial.csv")


# Generar reporte automatico
def actualizar_readme():
    btc, eth = obtener_precio_btc()

    temperatura, humedad, descripcion, sensacion = obtener_clima()

    ahora = datetime.now(timezone.utc).strftime(
        "%Y-%m-%d %H:%M:%S UTC"
    )

    guardar_historial(
        ahora, btc, eth, temperatura,
        humedad, descripcion, sensacion
    )

    contenido = f"""# Monitor Automático de Criptomonedas y Clima

Este repositorio se actualiza **automáticamente** usando **GitHub Actions** y Python.

## Cotización de criptomonedas

| Criptomoneda | Precio USD |
|---|---:|
| Bitcoin (BTC) | ${btc:,.2f} |
| Ethereum (ETH) | ${eth:,.2f} |

## Clima actual - Lima, Perú

| Indicador | Valor |
|---|---|
| Temperatura | {temperatura} °C |
| Sensación térmica | {sensacion} °C |
| Humedad | {humedad}% |
| Condición climática | {descripcion.capitalize()} |

## Historial de datos

Los datos de cada ejecución se almacenan en el siguiente archivo:

[Consultar historial CSV](historial.csv)

## Fuentes de información

- CoinGecko API
- OpenWeatherMap API

---

*Última actualización automática: {ahora}*
"""

    with open("README.md", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    print("README.md actualizado correctamente.")


if __name__ == "__main__":
    actualizar_readme()
