# Experimento D-004 — búsqueda de proto-objetos

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** aparecen candidatos operacionales a objetos en 8 de 10 semillas.

## Pregunta

¿Puede el campo producir configuraciones localizadas que conserven identidad informacional y continuidad espacial durante un periodo prolongado, sin que su forma o composición estén programadas?

## Diseño

Se reproduce la dinámica de D-001 con CTX-LOCAL, comparando retroacción desactivada (ganancia 0) y activada (ganancia 1). Se mantienen 40 células, 16 bits, población fija y 1.200 pasos. Se usan las diez semillas originales: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.

Se define un candidato a proto-objeto si cumple simultáneamente:
1. Es un componente espacial de al menos tres células (radio 0,04).
2. La distancia Hamming media entre sus miembros es ≤1 bit.
3. La distancia Hamming media entre sus miembros y el exterior es ≥3 bits.
4. Su mejor correspondencia con el grupo siguiente tiene Jaccard ≥0,70.
5. Mantiene estas condiciones durante al menos cuatro observaciones consecutivas, separadas por 100 pasos (mínimo 400 pasos).

La correspondencia se sigue mediante la mejor coincidencia Jaccard entre grupos consecutivos. No exige que la composición sea idéntica.

## Resultados

| Medición | Sin retroacción | Retroacción ganancia 1 |
|---|---:|---:|
| Semillas con al menos un candidato | 8/10 | 8/10 |
| Trayectorias candidatas | 9 | 9 |
| Observaciones consecutivas medias | 8,78 | 8,78 |
| Jaccard medio entre observaciones | 0,947 | 0,950 |
| Hamming interno medio | 0,028 | 0,028 |
| Hamming frente al exterior | 7,654 | 7,656 |

Los grupos candidatos empiezan con una media de 6,1 células y terminan con aproximadamente 7. Algunos persisten desde el paso 300 hasta el 1.200. En una semilla aparecen dos trayectorias candidatas distintas.

## Qué hemos observado

Hay configuraciones localizadas que:
- conservan una configuración informacional casi idéntica;
- permanecen reconocibles durante cientos de pasos;
- mantienen una diferencia clara respecto al exterior;
- toleran cambios parciales en la composición sin perder continuidad.

La retroacción de ganancia 1 apenas cambia este resultado frente a la condición sin retroacción. En esta combinación, la transformación contextual parece ser el factor principal de coherencia y continuidad observadas.

## Veredicto

**Sí aparecen candidatos operacionales a proto-objetos.** Es el primer resultado en el que coinciden localización, coherencia informacional y persistencia prolongada en una misma configuración.

Todavía no podemos llamarlos objetos autónomos. El criterio de persistencia sigue una mejor correspondencia entre grupos y no demuestra que la configuración pueda mantener o recuperar su identidad después de una perturbación externa. Tampoco se ha probado que actúe como unidad causal sobre el campo.

## Siguiente experimento

Seleccionar un candidato consolidado y aplicar una perturbación pequeña y controlada a una de sus células. Comparar con una réplica idéntica sin perturbación:
- si la configuración recupera su coherencia;
- si conserva su identidad espacial;
- si expulsa, incorpora o reorganiza miembros;
- si la perturbación se transmite al exterior.

Solo si la configuración muestra una respuesta colectiva diferenciada podremos avanzar hacia la idea de objeto autónomo.

## Artefactos

- Código reproducible: experiments/field_cellular/experiment_D_object_candidates.py.
- Resultados por semilla y trayectoria: results/field-cellular/experiment_D_004.json.

**Integridad:** no se modificaron los motores originales de Explorer.
