# Experimento C-001 — retroacción de actividad informacional sobre el movimiento

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** campaña refinada ejecutada; evidencia descriptiva de retroacción espacial.

## 1. Pregunta

¿La actividad producida por las transformaciones informacionales puede dejar una huella local que modifique el movimiento posterior y, por esa vía, la distribución de los encuentros?

## 2. Variable de campo

Cada célula tiene un valor provisional de actividad local A_i. Cuando una interacción cambia el estado de la célula receptora, se genera un pulso proporcional a los bits modificados:

A_i(t+1) = clip(0,95 A_i(t) + 0,05 media_local(A) + 0,02 × bits_modificados/16, 0, 1).

La actividad se difunde entre células situadas a menos de 0,15 y se disipa parcialmente en cada paso.

La atracción espacial entre dos células próximas se multiplica por:

1 + λ × (A_i + A_j)/2.

La repulsión, el ruido, la regla XOR, la población fija y los radios de interacción permanecen sin cambios. Se prueban λ = 0; 0,5; 1; 2; 5.

## 3. Calibración inicial descartada como configuración principal

Una primera prueba utilizó pulsos 0,25 y disipación lenta 0,985. La actividad media alcanzó aproximadamente 0,97 al final y la variable quedó demasiado cerca de la saturación. Aunque las agrupaciones cambiaron, esa configuración convertía la retroacción en una atracción casi constante.

Por ello se redujo el pulso a 0,02 y se aceleró la disipación. Los resultados principales siguientes corresponden a esta versión refinada.

## 4. Diseño

- 40 células, 16 bits, población fija.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- 1.200 pasos por ejecución.
- 2.400 interacciones totales por campaña (dos como máximo por paso).
- Cinco niveles de retroacción, incluido el control λ = 0.
- Observaciones a 100, 300, 600, 900 y 1.200 pasos.

## 5. Resultados

Medias de diez semillas:

| Paso | λ=0 componentes | λ=0,5 | λ=1 | λ=2 | λ=5 |
|---:|---:|---:|---:|---:|---:|
| 100 | 33,5 | 33,5 | 33,4 | 33,4 | 32,6 |
| 300 | 26,9 | 25,8 | 25,3 | 23,7 | 20,5 |
| 600 | 19,3 | 17,8 | 16,8 | 15,2 | 13,3 |
| 900 | 15,2 | 14,3 | 13,0 | 12,2 | 10,4 |
| 1.200 | 13,4 | 12,2 | 11,5 | 11,3 | 10,2 |

La proporción de encuentros entre células del mismo componente espacial también aumenta:

| Paso | λ=0 | λ=0,5 | λ=1 | λ=2 | λ=5 |
|---:|---:|---:|---:|---:|---:|
| 100 | 18,9 % | 18,8 % | 19,2 % | 19,2 % | 23,2 % |
| 300 | 45,5 % | 50,0 % | 50,8 % | 58,0 % | 72,2 % |
| 600 | 73,7 % | 80,6 % | 83,6 % | 90,1 % | 95,6 % |
| 900 | 85,8 % | 90,1 % | 93,1 % | 95,4 % | 98,9 % |
| 1.200 | 88,8 % | 93,5 % | 96,5 % | 97,1 % | 98,8 % |

Con λ=1, el número de componentes es menor que en el control en 9 de las 10 semillas; con λ=2 también en 9 de 10; con λ=5 en las 10. La tendencia aparece de forma consistente en esta campaña.

La actividad media final se mantiene alrededor de 0,59–0,61 y su desviación típica alrededor de 0,26–0,28. No se convierte en un valor uniforme: queda una distribución local de actividad.

## 6. Qué no cambia

La retroacción espacial no genera por sí misma estados informacionales compartidos:
- Hamming dentro de componentes al paso 1.200: aproximadamente 7,92–8,04 bits.
- Hamming entre componentes: aproximadamente 7,96–8,04 bits.

Por tanto, el efecto observado es principalmente organizativo y espacial. Las células se agrupan y sus encuentros se concentran dentro de los grupos, pero sus configuraciones binarias no convergen a una identidad común.

El total de interacciones se mantiene en 2.400 por ejecución. La retroacción no crea más oportunidades globales de interacción en esta campaña; cambia dónde se producen.

## 7. Veredicto

**Resultado positivo para la retroacción operacional:** la actividad informacional deja una huella local que modifica la atracción espacial. Ese cambio reorganiza los encuentros posteriores y aumenta la fracción de interacciones internas de los grupos.

La secuencia causal ensayada es:

transformación informacional → pulso local de actividad → modificación de atracción → cambio de proximidades y encuentros → nuevas transformaciones.

No es todavía una demostración de retroacción física ni de emergencia de partículas. Es una realimentación causal dentro del campo experimental.

## 8. Límites y siguiente paso

- Solo diez semillas.
- La variable A_i es una memoria local provisional y depende de la regla de pulso escogida.
- El movimiento se modifica mediante una ganancia multiplicativa de la atracción.
- No aparece semejanza informacional entre miembros del mismo grupo.
- La fuerza λ=5 es ya intensa; λ=0,5–2 ofrece un intervalo más moderado para futuras pruebas.

Siguiente paso: estudiar si la retroacción produce grupos con identidad dinámica persistente, y si una perturbación localizada en A_i puede reorganizar selectivamente un grupo. Mantener λ=1 como referencia moderada y λ=0 como control.

## 9. Artefactos

- Código reproducible: experiments/field_cellular/experiment_C_local_backreaction.py.
- Resultados por semilla y snapshots: results/field-cellular/experiment_C_001.json.

**Integridad:** no se modificaron los motores originales de Explorer.
