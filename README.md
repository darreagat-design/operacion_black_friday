# Operacion Black Friday

Proyecto enfocado en observabilidad, rendimiento y pruebas de carga. Este Sprint 1 deja listo un backend en Node.js + Express con endpoints para simular comportamientos reales de una aplicacion bajo prueba y exponer metricas compatibles con Prometheus.

## Arquitectura planeada

- `backend/`: API Express con endpoints de salud, lentitud, errores intermitentes, consumo de memoria y metricas.
- `frontend/`: futuro cliente en Next.js para visualizar el comportamiento del sistema.
- `monitoring/`: integraciones posteriores con Prometheus y Grafana.
- `k6/`: pruebas de carga que se agregaran en sprints siguientes.

## Endpoints disponibles

- `GET /api/health`: verifica que el servicio esta activo.
- `GET /api/slow`: responde con una demora aleatoria entre 3 y 5 segundos.
- `GET /api/random-error`: falla aleatoriamente entre aproximadamente 20% y 40% de las solicitudes.
- `GET /api/memory`: retiene bloques en memoria para simular crecimiento progresivo.
- `POST /api/memory/reset`: limpia la memoria retenida para reiniciar la prueba.
- `GET /metrics`: expone metricas en formato Prometheus.

## Ejecutar localmente

```bash
cd backend
npm install
npm run dev
```

La API quedara disponible en `http://localhost:4000`.

## Como probar

- `http://localhost:4000/api/health`
- `http://localhost:4000/metrics`

## Ejecucion con Docker

```bash
docker compose up --build
```

- Backend: `http://localhost:4000/api/health`
- Metrics: `http://localhost:4000/metrics`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3001`
- Usuario Grafana: `admin`
- Password Grafana: `admin`
