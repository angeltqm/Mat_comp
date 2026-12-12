# Regresión múltiple: temperatura en Hermosillo

## Problema y variables

Queremos estimar la temperatura máxima del día siguiente en Hermosillo, Sonora, con datos del día actual. La predicción se hace al terminar el día, cuando ya se conocen sus valores completos.

| Variable | Significado | Unidad | Por qué podría ayudar |
| --- | --- | --- | --- |
| x1 | Temperatura máxima de hoy | °C | El calor puede persistir al día siguiente |
| x2 | Temperatura mínima de hoy | °C | Indica cuánto se enfrió el ambiente |
| x3 | Humedad relativa media de hoy | % | La humedad influye en los cambios de temperatura |
| x4 | Velocidad máxima del viento de hoy | km/h | El viento puede acompañar cambios de masas de aire |
| x5 | Radiación solar total de hoy | MJ/m² | Refleja la energía solar recibida |
| y | Temperatura máxima de mañana | °C | Es el valor que se predice |

## Datos y método

Se usaron 10 registros formados con 11 días consecutivos, del 1 al 11 de noviembre de 2026. Cada registro une las variables de un día con la temperatura máxima del siguiente.

La fuente es la API de Open-Meteo que se vio en clase, [API histórica de Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api). Se consultaron el 30 de noviembre de 2026; los datos exactos se pueden ver en el archivo CSV.

Los primeros 8 registros, en orden de fecha, sirven para entrenar y los últimos 2 para probar. El programa en Python arma las ecuaciones normales con ciclos. Las resuelve con eliminación de Gauss, pivoteo parcial y escalado, sin librerías de cálculo.

## Resultados

En las dos pruebas, el modelo tuvo un error promedio de 1.28 °C.

**Ecuación obtenida:**

ŷ = 62.176639 − 0.903554·x1 + 0.048796·x2 − 0.204801·x3 + 0.255467·x4 − 0.047384·x5

| Caso | Fecha predicha | Valor real (°C) | Predicción (°C) | Error absoluto (°C) |
| --- | --- | --- | --- | --- |
| 1 | 10 nov 2026 | 30.50 | 31.48 | 0.98 |
| 2 | 11 nov 2026 | 30.50 | 28.92 | 1.58 |

Error promedio: 1.28 °C

**Caso nuevo** (promedio de cada variable en los 10 registros):

| x1 (°C) | x2 (°C) | x3 (%) | x4 (km/h) | x5 (MJ/m²) |
| --- | --- | --- | --- | --- |
| 27.93 | 17.53 | 61.60 | 14.22 | 16.513 |

Para un día con estas condiciones, el modelo estima una temperatura máxima de 28.03 °C para el día siguiente.

## Interpretación

**1. ¿Qué tan cercanas fueron las dos predicciones a los valores reales?**

En el primer caso el modelo predijo 0.98 °C de más, y en el segundo 1.58 °C de menos. Como comparación, suponer que mañana tendrá la misma máxima que hoy habría dado errores de 0.10 y 0.00 °C (promedio de 0.05 °C). En estas dos pruebas, esa regla simple fue mejor que el modelo. Los días de prueba tuvieron temperaturas muy estables.

**2. ¿Qué significa el error promedio en este problema?**

Es la distancia media, en °C, entre la temperatura máxima predicha y el valor de Open-Meteo en los dos días de prueba. En esta prueba, las predicciones se alejaron en promedio 1.28 °C. Con solo dos casos, no indica con seguridad cuánto fallará el modelo en otros días.

**3. ¿Qué otra variable podría ayudar a mejorar las predicciones? ¿Por qué?**

Podría ayudar la nubosidad pronosticada para mañana, disponible al momento de predecir. Las nubes cambian la radiación que llega al suelo y pueden influir en la temperatura máxima. Habría que probar si realmente reduce el error. Al agregarla, se necesitarían más de 7 registros de entrenamiento; conviene reunir bastantes más que los 8 actuales.