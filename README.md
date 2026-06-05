# Operación Black Friday

## Descripción general

Operación Black Friday es un proyecto de Ingeniería de Software orientado a evaluar el rendimiento y la observabilidad de una API simulada de comercio electrónico ante diferentes niveles de carga. La solución permite ejecutar un backend Node.js, recolectar métricas técnicas con Prometheus, visualizarlas en Grafana y validar el comportamiento del sistema mediante pruebas de carga con k6.

## Stack tecnológico

- Node.js + Express
- prom-client
- Docker Compose
- Prometheus
- Grafana
- k6

## Diagrama de arquitectura

```mermaid
flowchart LR
U[Usuario / Navegador] --> B[Backend Node.js + Express]
K[k6 - Pruebas de carga] --> B

B --> E1[Endpoint normal /api/health]
B --> E2[Endpoint lento /api/slow]
B --> E3[Endpoint error aleatorio /api/random-error]
B --> E4[Endpoint memoria /api/memory]
B --> M[/metrics]

M --> P[Prometheus]
P --> G[Grafana Dashboard]

D[(Docker Compose)] --> B
D --> P
D --> G
```

## Arquitectura del sistema

- `backend/`: API Express que simula una plataforma de comercio electrónico con endpoints normales, lentos, con errores controlados y consumo progresivo de memoria.
- `prom-client`: biblioteca usada por el backend para exponer métricas default de Node.js y métricas HTTP personalizadas.
- `Prometheus`: recolecta métricas desde `GET /metrics` cada 5 segundos.
- `Grafana`: consume Prometheus como datasource y muestra un dashboard provisionado automáticamente.
- `k6`: ejecuta escenarios de carga baja, media, alta y sostenida contra la API.
- `Docker Compose`: orquesta backend, Prometheus y Grafana en un entorno reproducible.

## Endpoints del backend

- `GET /api/health`: verifica que el servicio esté activo.
- `GET /api/slow`: simula latencia artificial entre 3 y 5 segundos.
- `GET /api/random-error`: simula errores intermitentes controlados.
- `GET /api/memory`: retiene bloques en memoria para simular crecimiento progresivo.
- `POST /api/memory/reset`: limpia la memoria retenida sin reiniciar el contenedor.
- `GET /metrics`: expone métricas en formato Prometheus.

## Ejecución con Docker

```bash
docker compose up --build
```

## URLs del entorno

- Backend: `http://localhost:4000`
- Health: `http://localhost:4000/api/health`
- Metrics: `http://localhost:4000/metrics`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3001`
- Usuario Grafana: `admin`
- Contraseña Grafana: `admin`

## Pruebas con k6

```bash
k6 run k6/scenario-low.js
k6 run k6/scenario-medium.js
k6 run k6/scenario-high.js
k6 run k6/soak-test.js
```

## Resumen de escenarios

| Escenario | Usuarios | Duración | Objetivo |
| --- | ---: | --- | --- |
| Carga baja | 50 | 2 minutos | Validar estabilidad inicial con tráfico moderado. |
| Carga media | 100 | 5 minutos | Observar latencia, errores y consumo con mayor concurrencia. |
| Carga alta | 200 | 10 minutos | Evaluar comportamiento bajo presión elevada. |
| Soak test | 50 | 20 minutos | Detectar degradación progresiva, memoria creciente y aumento de latencia. |

## Evidencias

Las capturas de terminal y Grafana se encuentran en la carpeta `docs/`. Estas evidencias muestran los resultados de k6 y el comportamiento observado en el dashboard durante cada escenario.

## Resultados

La tabla de resultados consolidados está disponible en `docs/resultados-k6.md`.

## Propuesta de optimización

- Implementar caché con Redis para respuestas frecuentes y datos de lectura intensiva.
- Agregar un balanceador de carga para distribuir tráfico entre varias instancias del backend.
- Refactorizar endpoints lentos y controlar la liberación de memoria para reducir retención innecesaria.
- Aplicar escalamiento horizontal o auto scaling como mejora futura ante picos reales de Black Friday.
- Incorporar circuit breakers y políticas de retry para servicios inestables.

## Conclusiones

El proyecto demuestra que un entorno contenerizado con métricas reales permite observar el comportamiento de una API bajo carga progresiva y sostenida. Prometheus y Grafana facilitan la detección de latencia, errores, consumo de CPU, memoria y event loop lag, mientras que k6 permite reproducir escenarios de tráfico similares a un evento de alta demanda. Los resultados indican estabilidad general, con puntos críticos esperados en latencia artificial y retención de memoria simulada.
