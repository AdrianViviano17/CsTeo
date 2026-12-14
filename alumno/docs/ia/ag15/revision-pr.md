# Revisión del Pull Request de la IA — HU-RC-21 (AG-15)

## 1. Hoja de revisión del PR (Paso 2)

| N.° | Línea(s) | Defecto | Riesgo | Compuerta que lo detectaría |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `borrador_ia/reembolso_v0.py` L. 3, 22-24 | Efecto secundario no pedido y ejecución de shell con `subprocess.run(..., shell=True)` interpolando `correo_cliente` y `monto`. | Alto / Seguridad: inyección de comandos y envío de correo fuera del alcance de `HU-RC-21`. | Compuerta 4 (`bandit` — `B602`) y Compuerta 3 (`ruff` — `S602`). |
| 2 | `borrador_ia/reembolso_v0.py` L. 5-8 | Intento de importar `reembolsos_peru` (dependencia no aprobada / inexistente) con respaldo a `round`. | Alto: riesgo de *slopsquatting* / paquete no aprobado y redondeo incorrecto. | Compuerta 6 (Dependencias aprobadas) y Compuerta 1 (Pruebas de la spec). |
| 3 | `borrador_ia/reembolso_v0.py` L. 21 | Límite de derivación escrito a mano (`500`) en vez de usar `politica.LIMITE_AGENTE` (`S/ 300`). | Alto: no deriva reembolsos entre `S/ 300.01` y `S/ 500.00`, incumpliendo la política. | Compuerta 7 (Regla de la política) y Compuerta 1 (Pruebas de la spec). |
| 4 | `borrador_ia/reembolso_v0.py` L. 20 | Uso de `float(monto_pagado)` y redondeo binario en vez de `Decimal` con redondeo mitad hacia arriba (`S/ 60.125` → `S/ 60.13`). | Medio/Alto: errores de precisión decimal y redondeo en soles. | Compuerta 1 (Pruebas de la spec: redondeo mitad hacia arriba). |
| 5 | `borrador_ia/reembolso_v0.py` L. 14 | Borde de 72 horas mal definido (`horas_antes > 72` en lugar de `>= 72`), dando 50 % a exactamente 72 h. | Medio: cobra/retiene de más al cancelar con 72 horas exactas. | Compuerta 1 (Pruebas de la spec: caso borde `72-100`). |
| 6 | `borrador_ia/reembolso_v0.py` L. 11-19 | No valida entradas inválidas (monto ≤ 0 o > 10 000, horas negativas, motivo desconocido) lanzando `ValueError`. | Medio: procesa entradas inválidas o motivos fuera de `MOTIVOS` sin error. | Compuerta 1 (Pruebas de la spec: `test_rechaza_entradas_invalidas`). |
| 7 | `tests_ia/test_reembolso_ia.py` L. 2, 9-11 | Prueba complaciente/errónea (`test_reembolso_medio` espera `50` para `72` horas; además L. 2 importa `reembolso_vo`). | Medio: valida un comportamiento contrario a la especificación y da falsa confianza. | Revisión humana y contraste con `tests/test_reembolso.py` (no la cubre `verificar.py` sobre `tests/`). |

## 2. Por qué ninguna compuerta sola basta
El borrador obtiene **94 % de cobertura** y pasa la compuerta de complejidad (`máxima 6`), pero falla 8 de las 15 pruebas de la especificación y solo pasa **2/7 compuertas**. Cada compuerta revisa un ángulo distinto:
- Cobertura y complejidad miden ejecución de líneas y estructura, no corrección funcional, seguridad ni cumplimiento de políticas.
- `ruff` y `bandit` detectan patrones de estilo/seguridad (`S602`, `B602`), pero no saben si `300` vs `500` o `72` vs `> 72` cumplen `HU-RC-21`.
- Las compuertas automáticas tampoco reemplazan la revisión humana para detectar pruebas complacientes en `tests_ia/` ni para asegurar que el equipo entienda cada línea.

## 3. Decisión para el PR (Paso 3)
**Decisión: Solicitar cambios (no fusionar).**
Las 3 pruebas que pasan en `tests_ia/test_reembolso_ia.py` y el mensaje «todas las pruebas pasan» no bastan porque las pruebas fueron generadas desde el borrador sin contrastar `HU-RC-21`, una de ellas (`test_reembolso_medio`) confirma el error de las 72 horas y no se cubren bordes de 24 h, `Decimal`, `LIMITE_AGENTE` ni entradas inválidas.

**Comentario para el PR:**
> Solicitar cambios: no se puede fusionar este PR. Aunque pasan las 3 pruebas de `tests_ia`, fallan 8/15 pruebas de la especificación y 2/7 compuertas. Por gravedad, se debe: (1) eliminar `subprocess.run(..., shell=True)` y el envío de correo; (2) quitar `reembolsos_peru` y `float`/redondeo incorrecto usando `Decimal` con redondeo mitad hacia arriba; (3) usar `politica.LIMITE_AGENTE` en vez de `500`; (4) corregir el borde de `>= 72` horas y validar entradas inválidas con `ValueError`; y (5) alinear las pruebas con la especificación.

## 4. Defecto más grave, comparación con P1 y socialización (Paso 4 y 6.2)
- **Defecto más grave:** `subprocess.run(..., shell=True)` con interpolación de datos y efecto secundario de correo no solicitado, por el riesgo de inyección de comandos y por alterar el propósito de la función.
- **Comparación con segunda revisión de IA (Prompt P1):** al pedirle a la IA actuar como revisor senior sin reescribir código, suele identificar defectos sintácticos/de seguridad evidentes (`shell=True`, `> 72`), pero puede pasar por alto reglas implícitas del repositorio (como el uso de `politica.LIMITE_AGENTE` o el contexto de AG-13/AG-14) o señalar observaciones menores. La decisión final es siempre humana.
- **Preguntas de socialización:**
  1. *¿Por qué las 3 pruebas del PR no demuestran que el código cumple la historia?* Porque son pocas, nacen del propio borrador y `test_reembolso_medio` da por válido un error en el borde de 72 horas, omitiendo redondeo `Decimal`, límite de S/ 300, 24 horas y entradas inválidas.
  2. *¿Qué defecto no habría detectado ninguna compuerta automática y solo una persona?* Una prueba complaciente/errónea en `tests_ia/test_reembolso_ia.py` (fuera de `tests/`) y la falta de comprensión real del código por parte del equipo.
  3. *¿Qué dice la cobertura del 94 % del borrador como medida de calidad?* Que ejecutar código no garantiza que haga lo correcto ni que las aserciones comprueben la regla de negocio.
  4. *¿Qué medirían para saber si la IA realmente acelera a su equipo?* Tiempo real por tarea frente a una línea base sin IA (evitando sesgo de percepción como en METR), porcentaje de compuertas que pasan al primer intento, cambios pedidos en code review, defectos post-fusión y claridad del equipo para explicar el código.