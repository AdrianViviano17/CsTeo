# Bitácora de Trabajo con IA — AG-15 (RutaColca)

## 1. Contexto y entorno
- **Repositorio / carpeta:** `/workspaces/CsTeo/alumno`
- **Módulo implementado:** `rutacolca/reembolso.py`
- **Resultado final:** `15 passed` en `tests/test_reembolso.py` y `7/7 compuertas` en `python calidad/verificar.py rutacolca.reembolso`.

## 2. Registro de prompts, ciclos TDD y correcciones
| Iteración / Etapa | Prompt o acción realizada | Correcciones al asistente / ajustes | Resultado |
| :--- | :--- | :--- | :--- |
| 1. Línea base del borrador | Ejecutar `pytest` en `tests_ia` y `tests` con `MODULO=borrador_ia.reembolso_v0`, más `verificar.py`. | Ninguna sobre el borrador (se deja intacto como evidencia del PR inicial). | `tests_ia`: 3 passed; `tests`: 8 failed, 7 passed; `verificar.py`: 2/7. |
| 2. Especificación y reglas | Completar `specs/hu-rc-21/spec.md` con 3 escenarios borde y redactar `AGENTS.md` con `Decimal`, `LIMITE_AGENTE`, `MOTIVOS` y prohibiciones. | Ajustar redacción para que los bordes y rechazos con `ValueError` sean verificables. | `spec.md` y `AGENTS.md` listos. |
| 3. Implementación TDD (`rutacolca/reembolso.py`) | Implementar `calcular_reembolso` usando `Decimal` (`ROUND_HALF_UP`), `LIMITE_AGENTE` y `MOTIVOS`, sin `shell=True` ni efectos secundarios. | En un intento intermedio hubo avisos de `ruff` (`F821`/`B015`/`E402`) y cobertura de `85 %` por ramas defensivas extra; se simplificó y ordenó el código. | `15/15` pruebas pasando y `7/7` compuertas aprobadas. |

## 3. Tiempo invertido y observaciones
- **Tiempo invertido:** *(56)*.
- **Observaciones del equipo:** trabajar desde la especificación y las pruebas antes del código, revisar cada cambio y validar con las 7 compuertas evitó arrastrar los defectos del borrador inicial.