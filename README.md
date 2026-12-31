# Precio y demanda de café

Proyecto de portafolio de microeconomía para estudiar cómo cambia la cantidad de café que las personas dicen que comprarían ante distintos precios.

## Pregunta

¿Cómo cambia la cantidad de tazas de café que una persona compraría por semana cuando cambia el precio por taza?

## Hipótesis

En promedio, la cantidad que las personas dicen que comprarían disminuye cuando sube el precio.

## Diseño y datos

El proyecto usará una encuesta breve. Cada participante indicará cuántas tazas compraría por semana a varios precios por taza. Antes de recolectar respuestas, se elegirán cinco precios realistas para una cafetería local y se anotará la moneda utilizada.

Cada fila de `data/respuestas.csv` representa la respuesta de una persona a un precio. El archivo empieza vacío a propósito; no contiene datos inventados. Se recomienda reunir respuestas voluntarias y no guardar nombres, correos ni otra información personal.

Esta encuesta mide intención declarada de compra, no compras observadas. Las conclusiones describirán a las personas encuestadas y no se presentarán como representativas de toda la población.

## Archivos

- `data/respuestas.csv`: plantilla para registrar las respuestas.
- `encuesta.md`: texto de la encuesta e instrucciones de recolección.

## Análisis previsto

1. Revisar valores faltantes, precios y cantidades.
2. Calcular la cantidad promedio declarada para cada precio.
3. Graficar precio frente a cantidad promedio.
4. Estimar la elasticidad precio de la demanda entre los precios menor y mayor usando el método del punto medio.
5. Resumir qué puede y qué no puede concluir una cafetería con estos datos.

## Estado

Diseño listo. Falta definir los precios locales, recolectar respuestas y completar el análisis con datos reales.
