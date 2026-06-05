# Pruebas de carga con k6

## Requisito

Instala `k6` antes de ejecutar los escenarios. Consulta la documentacion oficial de k6 para el metodo de instalacion que corresponda a tu sistema operativo.

## Escenarios disponibles

- `k6 run k6/scenario-low.js`: carga baja con 50 usuarios durante 2 minutos.
- `k6 run k6/scenario-medium.js`: carga media con 100 usuarios durante 5 minutos.
- `k6 run k6/scenario-high.js`: carga alta con 200 usuarios durante 10 minutos.
- `k6 run k6/soak-test.js`: prueba prolongada con 50 usuarios durante 20 minutos.

## Usar otra URL base

```bash
BASE_URL=http://localhost:4000 k6 run k6/scenario-low.js
```

En PowerShell:

```powershell
$env:BASE_URL="http://localhost:4000"
k6 run k6/scenario-low.js
```

## Que mide cada prueba

- Todas las pruebas revisan `/api/health`, `/api/slow`, `/api/random-error` y `/api/memory`.
- `health` se ejecuta en cada iteracion para validar disponibilidad.
- `slow` aparece con menor frecuencia para medir impacto de latencias de 3 a 5 segundos.
- `random-error` permite observar errores intermitentes controlados.
- `memory` se usa con baja frecuencia para evitar saturar la maquina demasiado rapido.
- Los thresholds revisan tasa de error, `checks` y P95 de latencia.
