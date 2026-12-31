# Plan de análisis

## Fuente pública

El BCRD publica el [IPC por artículos específicos, base 2019–2020](https://cdn.bancentral.gov.do/documents/estadisticas/precios/documents/ipc_articulos_base_2019-2020.xlsx). Sus informes mensuales también describen cambios de precios del café; por ejemplo, el [informe del IPC de febrero de 2026](https://cdn.bancentral.gov.do/documents/publicaciones-economicas/indice-de-precios-al-consumidor-informe-mensual/documents/Informe-IPC-2026-02.pdf) menciona el café entre los artículos que subieron ese mes. La metodología del BCRD identifica una serie de [café molido](https://cdn.bancentral.gov.do/documents/mig/otras-publicaciones/metodologia_ipc.pdf#page=18).

## Variables

- `month`: mes de observación, en formato `YYYY-MM`.
- `coffee_index`: índice de precios del café molido.
- `general_ipc`: índice general de precios al consumidor.

Se usarán observaciones mensuales desde octubre de 2019 hasta el último período disponible. Ambos índices deben tener la misma base y los mismos meses.

## Cálculos

La variación interanual se calcula como:

`100 * (índice_t / índice_t-12 - 1)`

El cambio acumulado entre el mes inicial y el final se calcula como:

`100 * (índice_final / índice_inicial - 1)`

## Interpretación

Una variación del índice de café mayor que la del IPC general significa que el café se encareció más que la canasta promedio en el período comparado. No demuestra por sí sola que las personas compren menos café ni por qué cambiaron los precios.

## Plantilla

`data/ipc_cafe.csv` tiene los nombres de columna esperados. Se llenará con los valores de la fuente oficial antes de calcular resultados.
