# Precio del café e inflación en República Dominicana

Proyecto de portafolio de microeconomía con datos públicos del Banco Central de la República Dominicana (BCRD). Analiza cómo ha cambiado el índice de precios del café molido frente al IPC general. No requiere encuestar personas.

## Pregunta

¿Cómo ha cambiado el precio del café molido desde la base del IPC 2019–2020 y cómo se compara con la inflación general?

## Datos

Usaremos la serie mensual de IPC por artículos específicos del BCRD y el índice general del IPC para el mismo período. El archivo `data/ipc_cafe.csv` es una plantilla; todavía no contiene cifras. El archivo oficial del BCRD se enlaza en `plan-de-analisis.md`.

## Análisis previsto

1. Revisar que los meses y valores estén completos.
2. Calcular la variación interanual del índice de café y del IPC general.
3. Comparar el cambio acumulado de ambos índices desde el mismo mes base.
4. Presentar la tendencia en un gráfico y explicar los límites de comparar un producto con la canasta completa.

## Límite importante

El IPC mide cambios de precios, no cuántas tazas compra la gente. Este proyecto puede describir inflación del café y compararla con el IPC general; no estima la elasticidad precio de la demanda.

## Archivos

- `plan-de-analisis.md`: fuente, pasos y definiciones.
- `data/ipc_cafe.csv`: plantilla para la serie mensual.
- `encuesta.md`: nota de que el plan inicial de encuesta fue reemplazado.
