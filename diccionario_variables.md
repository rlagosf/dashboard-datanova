# Diccionario de datos DataNova
Datos completamente sintéticos, sin información personal. Cada fila representa un producto, canal y semana.
| Columna | Definición |
|---|---|
| semana | Semana de observación, de 1 a 24. |
| periodo_etiqueta | Etiqueta textual de semana; no representa fecha calendario. |
| producto | Código ficticio P10, P11 o P12. |
| canal | Web o Tienda. |
| visitas | Visitas sintéticas asociadas a la combinación. |
| promocion | Indicador binario 0/1. |
| precio_unitario | Precio sintético por unidad (u. m.). |
| unidades | Unidades observadas sintéticas de la semana. |
| ingresos | unidades × precio_unitario, en unidades monetarias. |
| unidades_semana_siguiente | Objetivo sintético para entrenamiento y evaluación; NO corresponde a las unidades observadas de la misma semana. |
**Variables del modelo, en este orden semántico:** producto, canal, visitas, promocion, precio_unitario, unidades.
**Salida:** estimación de unidades de la semana siguiente (valor continuo; no equivale a ventas reales).
**Límites:** el conjunto no reproduce condiciones comerciales reales. El modelo se entrenó con semanas 1–18 y se evaluó con 19–24. No usar para decisiones comerciales reales.
