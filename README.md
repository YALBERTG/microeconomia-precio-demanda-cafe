# Precio y demanda de café

Proyecto de portafolio de microeconomía para estudiar cómo cambia la cantidad de café que las personas dicen que comprarían ante distintos precios.

## Pregunta

¿Cómo cambia la cantidad de tazas de café que una persona compraría por semana cuando cambia el precio por taza?

## Hipótesis

En promedio, la cantidad que las personas dicen que comprarían disminuye cuando sube el precio.

## Diseño y datos

El proyecto usará una encuesta breve sobre una taza regular de café americano, sin extras. Cada participante indicará cuántas tazas compraría por semana a varios precios por taza. La moneda será el peso dominicano (DOP).

Como escala inicial se proponen RD$60, RD$80, RD$100, RD$120 y RD$140. Son precios hipotéticos para la encuesta, no una lista de precios de una misma cafetería. Se eligieron como un rango redondeado alrededor de menús publicados que muestran café americano a RD$65, RD$95 y RD$120. Los precios pueden variar por ciudad, tamaño, impuestos y canal de venta; conviene revisar una cafetería cercana antes de recolectar respuestas.

Referencias de precios consultadas el 31 de diciembre de 2026:

- [Santo Domingo Café, menú](https://agora.com.do/wp-content/uploads/2025/03/Santo-Domingo-Cafe-AF-Menu-Regular-JUN-24-Agora-Mall_.pdf): americano RD$65; el menú indica ITBIS incluido y 10% de ley no incluido.
- [Café Santo Domingo Patio Chiquito, Uber Eats](https://www.ubereats.com/do/store/cafe-santo-domingo-patio-chiquito-santo-domingo/GICFjkgsXPumxEXGY6QrFg): americano RD$95.
- [La Campagna, menú de Santiago](https://www.lacampagna.com.do/images/menu/pdf/Juan_Pablo_Duarte_Santiago.pdf): americano RD$120; el menú indica que los impuestos no están incluidos.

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

Diseño y rango inicial de precios listos. Falta recolectar respuestas y completar el análisis con datos reales.
