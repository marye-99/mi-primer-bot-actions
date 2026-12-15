import requests
from datetime import datetime, timezone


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


def actualizar_readme():
    btc, eth = obtener_precio_btc()

    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    contenido = f"""# Monitor Automático de Criptomonedas

Este repositorio se actualiza **automáticamente** usando **GitHub Actions** y Python.

### Cotización Actual

* **Bitcoin (BTC):** `${btc:,.2f} USD`
* **Ethereum (ETH):** `${eth:,.2f} USD`

---

*Última actualización automática: {ahora}*
"""

    with open("README.md", "w", encoding="utf-8") as archivo:
        archivo.write(contenido)

    print("README.md actualizado correctamente.")


if __name__ == "__main__":
    actualizar_readme()
