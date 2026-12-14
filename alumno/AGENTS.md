# AGENTS.md · RutaColca 

## Proyecto
Plataforma de reservas de tours al valle del Colca. Python 3.10+ (objetivo Python 3.12). Paquete `rutacolca/`.
Las reglas compartidas del dominio están en `rutacolca/politica.py` (`LIMITE_AGENTE`, `MOTIVOS`): reutilízalas como fuente única, no las copies ni dupliques.

## Cómo trabajar
1. Lee siempre `specs/<historia>/spec.md`, `rutacolca/politica.py` y las pruebas en `tests/` antes de proponer o editar código.
2. Trabaja con TDD en tareas pequeñas (ciclo Rojo → Verde → Refactorizar): primero las pruebas en `tests/` definan el comportamiento esperado; luego el código mínimo en `rutacolca/` para hacerlas pasar y refactoriza manteniendo claridad y cobertura ≥ 90 %.
3. Haz cambios acotados por tarea y asegúrate de que cada integrante del equipo pueda explicar cada línea de código antes de fusionar.

## Compuertas obligatorias
Antes de proponer un cambio o dar por cerrada una tarea, debe pasar:
- `python -m pytest -q tests` (15/15 pruebas)
- `python calidad/verificar.py rutacolca.reembolso` (`Resultado: 7/7 compuertas`)

## Prohibido
- Usar dependencias externas que no estén en `calidad/dependencias_aprobadas.txt` ni inventar/importar paquetes inexistentes o no aprobados (como `reembolsos_peru`).
- Usar `shell=True`, `eval`, `exec` o introducir efectos secundarios no pedidos (envío de correos, llamadas de red o escritura de archivos) en funciones de cálculo.
- Escribir a mano límites o porcentajes de política ya definidos en `rutacolca/politica.py` (por ejemplo, usar literales `300` o `500` en lugar de `LIMITE_AGENTE`).
- Usar `float` para cálculos monetarios o redondeos con `round` en vez de `Decimal` con `ROUND_HALF_UP` a dos decimales.
- Incluir datos personales, claves, tokens o secretos en prompts, código o pruebas.