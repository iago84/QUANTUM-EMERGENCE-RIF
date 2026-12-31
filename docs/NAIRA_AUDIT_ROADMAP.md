# RIF — auditoría, checklist y roadmap
Fecha: 2026-12-31. Rama: audit/2026-12-31-roadmap.

## Diagnóstico provisional
La suite de CI observada el 2026-12-03 terminó correctamente. Esto acredita que los tests actuales pasan, no que la teoría física esté demostrada. SRF-006 usa mecánica cuántica estándar como benchmark y asume Born; SRF-010 sigue siendo un programa de unificación, no una derivación completa; SRF-011 necesita operacionalizar información, observador y lectura.

## Checklist P0 — rigor y reproducibilidad
- [ ] Ejecutar localmente toda la suite en entorno limpio y fijar versiones.
- [ ] Publicar matriz afirmación → definición → derivación → experimento → falsador.
- [ ] Separar explícitamente resultados matemáticos, simulaciones, analogías e hipótesis físicas.
- [ ] Definir formalmente la información relacional y demostrar invariancia/no trivialidad.
- [ ] Definir observador/readout como objeto interno o declarar la dependencia externa.
- [ ] Derivar reloj operacional y conversión a magnitudes físicas; no inferir tiempo físico de la ausencia sintáctica de una variable.
- [ ] Revisar dependencias/ciclos y estados de claims en SRF-010.
- [ ] Mantener benchmark cuántico estándar etiquetado como referencia, no como derivación RIF.

## Checklist P1 — programa científico
- [ ] Diseñar al menos una predicción cuantitativa exclusiva de RIF.
- [ ] Definir protocolo, datos, incertidumbre, controles y criterio de refutación antes de ejecutar.
- [ ] Comparar contra modelos nulos y teorías estándar.
- [ ] Añadir notebooks/artefactos reproducibles y exportar resultados.
- [ ] Revisión matemática externa de definiciones y teoremas.

## Roadmap
1. P0.1 reproducibilidad y mapa de afirmaciones.
2. P0.2 definiciones operacionales de SRF-011.
3. P0.3 auditoría de dependencias de SRF-010.
4. P1.1 predicción falsable y experimento controlado.
5. P2 publicación técnica revisada, solo tras superar validación.

## Criterio de salida
No etiquetar RIF como teoría física unificada hasta que exista una derivación consistente, predicciones cuantitativas propias y validación independiente. No se modificó código en esta rama.