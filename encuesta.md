# Encuesta: precio y compra de café

## Antes de empezar

Define cinco precios por taza usando los precios observados en cafeterías de tu zona. Registra la moneda y usa esos mismos precios para todas las personas. No recopiles nombres, correos ni datos que identifiquen a alguien.

## Texto para participantes

Estoy realizando un proyecto educativo de microeconomía sobre precios y demanda de café. La encuesta es voluntaria y anónima. Para cada precio, indica cuántas tazas de café comprarías normalmente en una semana si ese fuera el precio por taza. Puedes responder 0. No hay respuestas correctas o incorrectas.

## Preguntas

Para cada uno de los cinco precios definidos, pregunta:

> Si una taza de café costara [precio y moneda], ¿cuántas tazas comprarías en una semana normal?

Registra una respuesta numérica no negativa para cada precio. Usa un identificador anónimo como P001, P002 y así sucesivamente; no uses iniciales ni información personal.

## Registro

Guarda una fila por combinación de participante y precio en data/respuestas.csv con estas columnas:

- respondent_id: identificador anónimo.
- price_per_cup: precio por taza, en la moneda elegida.
- cups_per_week: cantidad declarada por semana.

Anota la moneda y los cinco precios finales en el README antes de iniciar la recolección.
