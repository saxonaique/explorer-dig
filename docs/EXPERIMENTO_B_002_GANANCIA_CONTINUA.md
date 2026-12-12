# Experimento B-002 — ganancia continua y modulación periódica

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** campaña ejecutada; señal de amplificación dependiente del periodo, todavía exploratoria.

## 1. Pregunta

¿La respuesta a una pequeña perturbación cambia cuando la intensidad de la transformación informacional varía de forma continua y periódica? ¿Existe algún intervalo de periodos que amplifique más la diferencia entre una rama intervenida y su control?

## 2. Definición operacional de ganancia

En cada interacción se calcula el XOR de los estados de las dos células. Se elige una célula receptora. Para cada bit que difiere entre el estado receptor y el resultado XOR, el receptor adopta el bit XOR con probabilidad g(t). Los bits que ya coinciden no cambian.

- Ganancia constante: g = 0,05; 0,35; 0,65.
- Ganancia periódica: g(t) = clip(0,35 + 0,30 sin(2πt/T), 0,1).
- Periodos: 20, 40, 80, 160, 320, 640 y 1.280 pasos.
- Referencia adicional: XOR completo, equivalente a g = 1.

La ganancia es continua en su definición, aunque la actualización de cada bit sea probabilística. Es un mecanismo experimental, no una ecuación tomada de la física.

## 3. Diseño emparejado

- 40 células, 16 bits, población fija.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- 400 pasos previos con la dinámica espacial original y XOR completo.
- Se identifica el componente espacial mayor con radio 0,04; tamaño medio 6,7 células (rango 4–12).
- Se clona el estado y se cambian únicamente dos bits de una célula del grupo elegido.
- Control e intervención comparten exactamente la misma secuencia espacial de encuentros, receptores y números aleatorios por bit.
- Se ejecutan 1.280 pasos posteriores y se mide la distancia Hamming entre ambas ramas.

El movimiento no depende de la información en esta campaña. Por ello, las ramas emparejadas tienen exactamente los mismos encuentros; se aísla la respuesta informacional.

## 4. Resultados principales al paso 1.280

Media de diez semillas. La intervención inicial introduce dos bits de diferencia:

| Condición | Diferencias finales (bits) | Células afectadas | Hamming medio en grupo original | Hamming medio externo |
|---|---:|---:|---:|---:|
| XOR completo | 8,4 | 10,5 % | 0,85 | 0,084 |
| Ganancia constante 0,05 | 8,8 | 15,8 % | 1,09 | 0,054 |
| Ganancia constante 0,35 | 7,7 | 14,8 % | 0,87 | 0,056 |
| Ganancia constante 0,65 | 7,6 | 15,8 % | 0,84 | 0,056 |
| Periodo 20 | 8,6 | 16,5 % | 0,96 | 0,066 |
| Periodo 40 | 10,1 | 17,8 % | 1,08 | 0,081 |
| Periodo 80 | 10,2 | 19,0 % | 1,12 | 0,081 |
| Periodo 160 | 9,3 | 16,8 % | 1,04 | 0,066 |
| Periodo 320 | 9,1 | 17,0 % | 1,00 | 0,069 |
| Periodo 640 | 7,8 | 16,5 % | 0,82 | 0,063 |
| Periodo 1.280 | 9,4 | 18,2 % | 1,13 | 0,060 |

El periodo 80 produce la mayor diferencia media al final, seguido muy de cerca por el periodo 40. Frente a la ganancia constante 0,35, el periodo 80 termina con más bits de diferencia en 8 de las 10 semillas. Frente a XOR completo también supera el resultado final en 8 de las 10 semillas.

La diferencia final del periodo 80 oscila entre 5 y 15 bits según la semilla. No hay un resultado idéntico en todas las ejecuciones.

## 5. Evolución temporal

Media de bits diferentes entre intervención y control:

| Pasos posteriores | XOR completo | Ganancia constante 0,35 | Periodo 40 | Periodo 80 | Periodo 160 |
|---:|---:|---:|---:|---:|---:|
| 0 | 2,0 | 2,0 | 2,0 | 2,0 | 2,0 |
| 100 | 8,6 | 7,0 | 6,8 | 7,1 | 7,7 |
| 200 | 8,2 | 8,7 | 6,8 | 9,1 | 8,7 |
| 400 | 7,6 | 9,1 | 8,3 | 9,8 | 8,0 |
| 800 | 8,6 | 9,4 | 9,4 | 8,7 | 8,2 |
| 1.280 | 8,4 | 7,7 | 10,1 | 10,2 | 9,3 |

La diferencia puede aumentar, disminuir y volver a aumentar. No es una amplificación monotónica. La señal de los periodos 40–80 es una respuesta temporal modulada, no un crecimiento exponencial demostrado.

## 6. Interpretación

1. Una perturbación de dos bits puede generar diferencias posteriores en varias células, principalmente en el grupo espacial donde se introduce.
2. La ganancia constante produce una respuesta comparable a XOR completo, pero no maximiza de forma consistente la diferencia final.
3. La modulación periódica en el intervalo de 40–80 pasos muestra una respuesta media mayor en esta campaña.
4. El máximo no es estrecho ni está suficientemente caracterizado: periodos 40 y 80 son parecidos, y 160 conserva parte del efecto.
5. La respuesta sigue siendo pequeña respecto a los 640 bits disponibles en la población. No se ha observado una cascada macroscópica ni una configuración nueva persistente.

## 7. Veredicto

**Se detecta una sensibilidad dependiente del periodo de modulación, compatible con una posible amplificación selectiva débil. No se puede afirmar todavía que sea resonancia paramétrica.**

La señal más interesante está entre 40 y 80 pasos. La campaña tiene diez semillas y se exploraron varios periodos, por lo que el máximo observado puede depender de la selección de frecuencias y de la variabilidad entre semillas.

## 8. Próxima prueba

Antes de avanzar a C, conviene refinar B en torno al intervalo 40–80:
- ampliar el número de semillas;
- barrer periodos intermedios;
- comparar varias amplitudes de modulación;
- comprobar si el máximo se reproduce y si existe una banda de respuesta estable.

Si la señal desaparece con estos controles, se archivará como un efecto débil de esta configuración, no como resonancia. Si persiste, tendremos una base más sólida para estudiar retroacción.

## 9. Artefactos

- Código reproducible: experiments/field_cellular/experiment_B_continuous_gain.py.
- Resultados por semilla y agregados: results/field_cellular/experiment_B_002.json.

**Integridad:** no se modificaron los motores originales ni la dinámica espacial de referencia.
