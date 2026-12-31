# Encuesta: precio y compra de café

## Antes de empezar

Usa estos cinco precios por taza de café americano regular: RD$60, RD$80, RD$100, RD$120 y RD$140. Son valores hipotéticos basados en un rango de menús publicados; antes de encuestar, compáralos con una cafetería cercana y mantén la misma bebida y tamaño en todas las preguntas. No recopiles nombres, correos ni datos que identifiquen a alguien.

## Texto para participantes

Estoy realizando un proyecto educativo de microeconomía sobre precios y demanda de café. La encuesta es voluntaria y anónima. Para cada precio, indica cuántas tazas de café americano regular comprarías normalmente en una semana si ese fuera el precio por taza. Puedes responder 0. No hay respuestas correctas o incorrectas.

## Preguntas

Para cada uno de los cinco precios, pregunta:

> Si una taza regular de café americano costara [RD$60 / RD$80 / RD$100 / RD$120 / RD$140], ¿cuántas tazas comprarías en una semana normal?

Registra una respuesta numérica no negativa para cada precio. Usa un identificador anónimo como P001, P002 y así sucesivamente; no uses iniciales ni información personal.

## Registro

Guarda una fila por combinación de participante y precio en data/respuestas.csv con estas columnas:

- respondent_id: identificador anónimo.
- price_per_cup: precio por taza, en DOP.
- cups_per_week: cantidad declarada por semana.

Si ajustas algún precio tras revisar tu cafetería local, actualiza también el README y aplica la misma escala a todas las respuestas.
