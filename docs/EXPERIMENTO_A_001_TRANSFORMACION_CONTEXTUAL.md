# Experimento A-001 — segunda transformación informacional contextual

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** ejecución reproducida desde el script archivado; exploratorio.  
**Motor de referencia:** dinámica espacial fija de 40 células; no se modifican los motores originales.

## 1. Pregunta

¿Una transformación informacional no equivalente a XOR, dependiente del contexto local del campo, produce una dinámica distinta y reproducible?

## 2. Diseño

- 40 células, 16 bits por célula, población fija.
- Espacio toroidal 2D.
- 1.200 pasos por ejecución.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Movimiento original: atracción dentro de 0,15; repulsión dentro de 0,04; escala 0,004; ruido 0,002.
- Interacciones dentro de 0,13; máximo dos parejas por paso.
- Se actualiza un participante elegido al azar.
- No hay nacimientos, muertes ni acoplamiento información-movimiento.
- Los flujos aleatorios para movimiento, selección de encuentros/objetivo y control contextual están separados.

## 3. Transformaciones comparadas

### XOR
La célula objetivo recibe el XOR bit a bit de los estados de las dos células que interactúan.

### Mayoría contextual local (CTX-LOCAL)
1. Se calcula el punto medio toroidal de la pareja.
2. Se identifican terceras células dentro de 0,13 de ese punto medio.
3. Para cada bit se calcula la mayoría entre esas células. En caso de empate se conserva el bit actual de la célula objetivo. Si no hay terceras células, se conserva el estado de la célula objetivo como contexto.
4. El nuevo estado se calcula mediante mayoría bit a bit de los dos participantes y el contexto: `(a & b) | (a & c) | (b & c)`.

Esta regla es no lineal y depende del estado local. Tiene una tendencia explícita a favorecer acuerdos bit a bit; por tanto, una reducción de diversidad no sería por sí sola una sorpresa ni evidencia de emergencia. La pregunta es si el contexto local produce una organización diferente de los controles.

### Controles
- **CTX-RANDOM:** el tercer contexto procede de una célula aleatoria de la población, no de la zona local.
- **CTX-FROZEN:** el contexto se calcula en la misma zona espacial, pero usando los estados iniciales congelados durante toda la simulación.

Las cuatro variantes comparten las mismas condiciones iniciales, trayectorias espaciales, encuentros elegibles y selección de célula objetivo para cada semilla. Se verificó que las posiciones finales coinciden exactamente entre variantes en las diez semillas.

## 4. Resultados al paso 1.200

Medias de diez semillas:

| Métrica | XOR | CTX-LOCAL | CTX-RANDOM | CTX-FROZEN |
|---|---:|---:|---:|---:|
| Estados únicos | 40,0 | 10,5 | 7,6 | 15,1 |
| Hamming medio entre todas las parejas | 7,968 | 6,808 | 2,647 | 6,749 |
| Hamming en parejas a distancia <0,13 | 7,979 | 0,194 | 0,039 | 0,513 |
| Hamming en parejas a distancia ≥0,13 | 7,970 | 7,728 | 3,015 | 7,619 |
| Entropía binaria media por bit | 0,979 | 0,865 | 0,384 | 0,860 |
| Cambios de bit acumulados | 19.230,7 | 324,9 | 536,7 | 527,6 |

La entropía binaria por bit es una descripción de la distribución de ceros y unos entre las 40 células; no es entropía termodinámica ni una medida completa de información.

### Evolución temporal de CTX-LOCAL

| Paso | Estados únicos | Hamming medio global | Entropía binaria media |
|---:|---:|---:|---:|
| 100 | 21,3 | 7,262 | 0,912 |
| 300 | 16,2 | 7,104 | 0,896 |
| 600 | 13,3 | 6,907 | 0,876 |
| 900 | 11,0 | 6,808 | 0,866 |
| 1.200 | 10,5 | 6,808 | 0,865 |

### Variabilidad entre semillas

CTX-LOCAL:
- Estados únicos: 8–13.
- Hamming global: 5,42–7,79.
- Hamming entre parejas próximas: 0,00–0,42.
- Hamming entre parejas lejanas: 6,33–8,90.

Los resultados muestran variación entre semillas, pero la separación entre parejas próximas y lejanas aparece en las diez ejecuciones.

## 5. Interpretación

1. XOR conserva diversidad elevada y no genera semejanza espacial apreciable en esta campaña.
2. CTX-LOCAL produce una fuerte semejanza entre células próximas, mientras conserva diferencias importantes entre células lejanas. La organización informacional es espacialmente selectiva.
3. CTX-RANDOM conduce a una homogeneización mucho más global: disminuyen la distancia Hamming y la diversidad en toda la población. Esto indica que no basta con introducir una tercera configuración; importa que el contexto sea local.
4. CTX-FROZEN también reduce diferencias locales, pero menos que CTX-LOCAL. La actualización dinámica del contexto parece contribuir al efecto.
5. Las trayectorias espaciales son idénticas entre variantes. Por tanto, las diferencias observadas proceden de la transformación informacional, no de que una variante haya creado agrupaciones geométricas distintas.

## 6. Veredicto

**Resultado positivo para la hipótesis operacional de A:** una transformación contextual no lineal puede producir una dinámica informacional distinta de XOR. En esta configuración, el contexto local favorece coherencia informacional entre células próximas sin homogeneizar por completo toda la población.

Esto todavía no demuestra:
- resonancia o amplificación paramétrica;
- retroacción sobre el movimiento;
- aparición de objetos persistentes;
- una equivalencia con mecanismos de campos físicos.

La regla CTX-LOCAL contiene una tendencia explícita a la mayoría/consenso. El resultado demuestra el efecto de esa regla en el campo experimental, no que la naturaleza deba utilizarla.

## 7. Limitaciones y siguiente paso

- Solo diez semillas y una escala temporal de 1.200 pasos.
- Se ha estudiado una regla contextual concreta, no una familia completa de transformaciones.
- El radio 0,13 define tanto los encuentros como el vecindario contextual.
- No se ha añadido memoria histórica ni acoplamiento informacional al movimiento.
- La métrica Hamming mide diferencias de bits, no función o significado.

Siguiente paso dentro de A: repetir con variación controlada del radio contextual y del tamaño de la vecindad, manteniendo el resto fijo. Comprobar si la coherencia local es robusta o aparece solo en un intervalo estrecho. Después se podrá congelar A y pasar a B: amplificación selectiva de fluctuaciones.

## 8. Artefactos

- Script reproducible: `experiments/field_cellular/experiment_A_context_transform.py`.
- Resultados por semilla y agregados: `results/field_cellular/experiment_A_001.json`.

**Integridad:** no se modificaron `field.py`, `spatial_field.py` ni los motores originales de Explorer.
