# Resultados de pruebas k6

## Resumen ejecutivo

Describe aqui el comportamiento general del sistema durante las pruebas, los riesgos encontrados y si el backend cumplio con los objetivos del sprint.

## Tabla consolidada

| Escenario | Usuarios | Duracion | Latencia promedio | P95 | Error rate | Throughput | Observaciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Carga baja | 50 | 2 min | 503.39 ms | 4.24 s | 7.63% | 43.83 req/s | El sistema respondió correctamente. Los errores corresponden al endpoint `/api/random-error`, que falla de forma controlada. |
| Carga media | 100 | 5 min | 554.57 ms | 4.27 s | 8.33% | 89.39 req/s | El sistema mantuvo estabilidad con mayor concurrencia. La latencia P95 se mantuvo dentro del umbral esperado por el endpoint lento. |
| Carga alta | 200 | 10 min | 635.53 ms | 4.39 s | 8.53% | 171.13 req/s | El sistema soportó la carga alta sin fallos críticos. El P95 aumentó levemente, pero se mantuvo bajo el umbral definido de 6 segundos. |
| Soak test | 50 | 20 min | 476.12 ms | 4.33 s | 7.85% | 47.92 req/s | El sistema se mantuvo disponible durante una carga sostenida. La memoria mostró retención controlada por `/api/memory`, sin caída del servicio. |

## Detalle por escenario

### Carga baja

| Metrica | Valor |
| --- | --- |
| Usuarios virtuales | 50 |
| Duracion | 2 min |
| Latencia promedio | 503.39 ms |
| P95 | 4.24 s |
| Error rate | 7.63% |
| Throughput | 43.83 req/s |

Observaciones:

Durante el escenario de carga baja, el sistema procesó 5,491 solicitudes con 100% de checks exitosos. La latencia promedio fue baja, mientras que el P95 alcanzó 4.24 segundos debido al endpoint `/api/slow`, el cual introduce una espera artificial de entre 3 y 5 segundos. El porcentaje de errores fue de 7.63%, correspondiente al comportamiento esperado del endpoint `/api/random-error`, que simula fallos controlados.

### Carga media

| Metrica | Valor |
| --- | --- |
| Usuarios virtuales | 100 |
| Duracion | 5 min |
| Latencia promedio | 554.57 ms |
| P95 | 4.27 s |
| Error rate | 8.33% |
| Throughput | 89.39 req/s |

Observaciones:

Durante el escenario de carga media, el sistema procesó 27,305 solicitudes con 100% de checks exitosos. A pesar de duplicar la cantidad de usuarios virtuales respecto a la carga baja, la latencia promedio solo aumentó ligeramente. El P95 se mantuvo en 4.27 segundos, valor esperado debido al endpoint lento. La tasa de errores fue de 8.33%, asociada al endpoint `/api/random-error`, por lo que no representa una caída inesperada del sistema.

### Carga alta

| Metrica | Valor |
| --- | --- |
| Usuarios virtuales | 200 |
| Duracion | 10 min |
| Latencia promedio | 635.53 ms |
| P95 | 4.39 s |
| Error rate | 8.53% |
| Throughput | 171.13 req/s |

Observaciones:

Durante el escenario de carga alta, el sistema procesó 103,686 solicitudes con 100% de checks exitosos. La latencia promedio aumentó a 635.53 ms, lo cual es esperable por el incremento de usuarios virtuales a 200. El percentil 95 fue de 4.39 segundos, manteniéndose dentro del umbral configurado de 6 segundos. La tasa de error fue de 8.53%, asociada al endpoint `/api/random-error`, por lo que corresponde a fallos simulados y no a una caída inesperada del sistema. El throughput alcanzó 171.13 solicitudes por segundo, evidenciando que la API pudo procesar una carga considerable sin incumplir los thresholds definidos.

### Soak test

| Metrica | Valor |
| --- | --- |
| Usuarios virtuales | 50 |
| Duracion | 20 min |
| Latencia promedio | 476.12 ms |
| P95 | 4.33 s |
| Error rate | 7.85% |
| Throughput | 47.92 req/s |

Observaciones:

Durante el soak test, el sistema procesó 57,724 solicitudes durante 20 minutos con 50 usuarios virtuales sostenidos. Los checks se mantuvieron en 100%, por lo que no se evidenciaron fallos críticos en la disponibilidad del servicio. La latencia promedio fue de 476.12 ms y el P95 alcanzó 4.33 segundos, valor esperado por la presencia del endpoint `/api/slow`.

La tasa de error fue de 7.85%, asociada al comportamiento controlado del endpoint `/api/random-error`, el cual fue diseñado para responder ocasionalmente con HTTP 500. En Grafana se observó incremento en memoria RAM debido al endpoint `/api/memory`, lo que permite identificar una retención controlada de objetos en memoria. Aun así, el servicio permaneció activo durante toda la prueba, por lo que el sistema soportó la carga sostenida sin caídas inesperadas.

