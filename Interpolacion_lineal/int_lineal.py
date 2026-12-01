# Utilice la Api de open-meteo para esta actividad
import csv
import json
import os
import sys
from datetime import date
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO = os.path.join(CARPETA, "datos_clima_hermosillo.csv")

INICIO = "2026-11-9"
FIN = "2026-11-11"

VARIABLES = ["temperature_2m_max", "temperature_2m_min", "relative_humidity_2m_mean",
             "wind_speed_10m_max", "shortwave_radiation_sum"]
COLUMNAS = ["temp_max_hoy_C", "temp_min_hoy_C", "humedad_media_hoy_pct",
            "viento_max_hoy_kmh", "radiacion_hoy_MJ_m2"]
OBJETIVO = "temp_max_manana_C"

URL = "https://archive-api.open-meteo.com/v1/archive?" + urlencode({
    "latitude": 29.0729,
    "longitude": -110.9559,
    "start_date": INICIO,
    "end_date": FIN,
    "daily": ",".join(VARIABLES),
    "timezone": "America/Hermosillo",
    "temperature_unit": "celsius",
    "wind_speed_unit": "kmh",
}, safe=",/")


def descargar_datos():
    try:
        with urlopen(URL, timeout=30) as respuesta:
            diario = json.load(respuesta)["daily"]
    except HTTPError as e:
        sys.exit(f"La API rechazo la consulta ({e.code}): {e.read().decode(errors='replace')}")
    except (URLError, TimeoutError, ValueError, KeyError) as e:
        sys.exit(f"No se pudieron obtener los datos: {e}")

    fechas = diario["time"]
    if len(fechas) != 11 or any(None in diario[v] or len(diario[v]) != 11 for v in VARIABLES):
        sys.exit("La API devolvio datos incompletos. No se guardo el CSV.")

    filas = []
    for i in range(10):
        fila = {"registro": i + 1, "fecha_hoy": fechas[i], "fecha_manana": fechas[i + 1]}
        for variable, columna in zip(VARIABLES, COLUMNAS):
            fila[columna] = diario[variable][i]
        fila[OBJETIVO] = diario["temperature_2m_max"][i + 1]
        fila["conjunto"] = "Entrenamiento" if i < 8 else "Prueba"
        fila["lugar"] = "Hermosillo, Sonora, México"
        fila["fecha_consulta"] = date.today().isoformat()
        fila["fuente_url"] = URL
        filas.append(fila)

    with open(ARCHIVO, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=filas[0].keys())
        escritor.writeheader()
        escritor.writerows(filas)


def leer_datos():
    with open(ARCHIVO, newline="", encoding="utf-8-sig") as archivo:
        return [{"id": f["registro"],
                 "x": [float(f[c]) for c in COLUMNAS],
                 "y": float(f[OBJETIVO])} for f in csv.DictReader(archivo)]


def ecuaciones_normales(datos):
    """Construye (X^T X) b = X^T y usando ciclos."""
    n = len(datos[0]["x"]) + 1
    A = [[0.0] * n for _ in range(n)]
    c = [0.0] * n
    for registro in datos:
        fila = [1.0] + [float(v) for v in registro["x"]]  # el 1 corresponde a b0
        for i in range(n):
            c[i] += fila[i] * registro["y"]
            for j in range(n):
                A[i][j] += fila[i] * fila[j]
    return A, c


def gauss(A, c):
    """Eliminacion de Gauss con pivoteo parcial y sustitucion hacia atras."""
    n = len(c)
    M = [A[i][:] + [c[i]] for i in range(n)]

    escala = [A[i][i] ** 0.5 for i in range(n)]
    if min(escala) == 0:
        sys.exit("Una variable vale cero en todo el entrenamiento; no se puede ajustar.")
    for i in range(n):
        for j in range(n):
            M[i][j] /= escala[i] * escala[j]
        M[i][n] /= escala[i]

    for col in range(n):
        pivote = max(range(col, n), key=lambda f: abs(M[f][col]))
        if abs(M[pivote][col]) < 1e-12:
            sys.exit("El sistema no tiene solucion unica (o casi): revisen que no haya "
                     "variables constantes, repetidas o combinaciones de otras.")
        M[col], M[pivote] = M[pivote], M[col]
        for f in range(col + 1, n):
            factor = M[f][col] / M[col][col]
            for j in range(col, n + 1):
                M[f][j] -= factor * M[col][j]

    z = [0.0] * n
    for i in range(n - 1, -1, -1):
        suma = 0.0
        for j in range(i + 1, n):
            suma += M[i][j] * z[j]
        z[i] = (M[i][n] - suma) / M[i][i]
    return [z[i] / escala[i] for i in range(n)]


def predecir(b, x):
    resultado = b[0]
    for i in range(len(x)):
        resultado += b[i + 1] * x[i]
    return resultado


def main():
    if not os.path.exists(ARCHIVO):
        print("Descargando datos de Open-Meteo...")
        descargar_datos()
    registros = leer_datos()
    entrenamiento, prueba = registros[:8], registros[8:]

    print("Entrenamiento: registros 1 a 8. Prueba: registros 9 y 10.")
    b = gauss(*ecuaciones_normales(entrenamiento))

    ecuacion = f"y = {b[0]:.6f}"
    for i in range(1, len(b)):
        signo = "+" if b[i] >= 0 else "-"
        ecuacion += f" {signo} {abs(b[i]):.6f}*x{i}"
    print("\nEcuación:", ecuacion)
    for i, nombre in enumerate(COLUMNAS, start=1):
        print(f"  x{i} = {nombre}")

    print(f"\n{'Caso':<6}{'Real (°C)':>12}{'Predicción':>14}{'Error abs.':>14}")
    errores = []
    for caso, r in enumerate(prueba, start=1):
        estimado = predecir(b, r["x"])
        errores.append(abs(r["y"] - estimado))
        print(f"{caso:<6}{r['y']:>12.2f}{estimado:>14.2f}{errores[-1]:>14.2f}")
    print(f"Error promedio: {sum(errores) / len(errores):.2f} °C")

    nuevo = []
    print("\nCaso nuevo (promedio de cada variable en los 10 registros):")
    for j, nombre in enumerate(COLUMNAS):
        nuevo.append(sum(r["x"][j] for r in registros) / len(registros))
        print(f"  {nombre} = {nuevo[j]:.4f}")
    print(f"\nPara un dia con estas condiciones, el modelo estima una temperatura maxima "
          f"de {predecir(b, nuevo):.2f} °C para el día siguiente.")


if __name__ == "__main__":
    main()