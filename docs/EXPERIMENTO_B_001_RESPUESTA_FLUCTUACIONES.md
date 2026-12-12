# Experimento B-001 — respuesta de fluctuaciones y modulación periódica

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** campaña exploratoria ejecutada con diez semillas; no se detecta resonancia paramétrica bajo la regla ensayada.  
**Relación con A:** usa XOR y la transformación contextual CTX-LOCAL definida en A-001.

## 1. Pregunta

¿Una pequeña perturbación informacional puede amplificarse, amortiguarse o propagarse de forma selectiva? ¿La modulación periódica de la mezcla entre XOR y CTX-LOCAL produce una respuesta dependiente de la frecuencia?

## 2. Diseño y controles

- 40 células, 16 bits, población fija.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Campo espacial de referencia sin acoplamiento información-movimiento.
- Se evoluciona el campo hasta el paso 400; se identifica el componente espacial mayor con radio 0,04.
- Se elige determinísticamente la célula de menor ID dentro del componente mayor.
- Se clona el estado completo para control e intervención; se cambia únicamente dos bits de la célula elegida mediante XOR con `0b11`.
- Los generadores aleatorios de movimiento y encuentros se clonan. Como la información no modifica el movimiento en esta campaña, ambas ramas conservan exactamente las mismas trayectorias y encuentros.
- Se mide la distancia Hamming entre la rama intervenida y su control emparejado.

## 3. B-001: perturbación bajo reglas estáticas

Se comparan XOR y CTX-LOCAL, con la misma regla utilizada antes y después de la intervención.

El tamaño medio del grupo intervenido fue 6,7 células (rango 4–12).

### XOR

A los 800 pasos posteriores:
- 51,1 % de las células del grupo original presenta alguna diferencia respecto al control.
- 2,9 % de las células externas presenta alguna diferencia.
- Hamming medio por célula: 1,022 bits dentro del grupo y 0,058 fuera.
- La diferencia inicial se propaga y persiste principalmente dentro del grupo.

### CTX-LOCAL

La perturbación se amortigua con rapidez:
- A los 10 pasos, el 11,0 % de las células del grupo presenta alguna diferencia.
- A los 50 pasos, la diferencia ha desaparecido en las diez semillas.
- No se observa propagación al exterior.

En esta configuración, la regla contextual mayoritaria actúa como un mecanismo de amortiguación de perturbaciones pequeñas.

## 4. B-002: modulación periódica de la transformación

Se parte de snapshots obtenidos tras 400 pasos de dinámica XOR. Después se comparan dos ramas, una intervenida y otra de control, bajo distintas políticas de transformación:

- XOR constante.
- CTX-LOCAL constante.
- Mezcla constante 50/50.
- Mezcla periódica con probabilidad de aplicar CTX-LOCAL:
  `q(t) = 0,5 + 0,5 sin(2πt/T)`.
- Periodos T = 20, 40, 80, 160, 320 y 640 pasos.

La selección de la transformación usa un generador independiente clonado entre las dos ramas, para que la única diferencia entre ellas sea la perturbación inicial.

### Hamming medio por célula entre intervención y control

| Política | 100 pasos | 200 pasos | 400 pasos | 800 pasos |
|---|---:|---:|---:|---:|
| XOR constante | 0,215 | 0,205 | 0,190 | 0,215 |
| CTX-LOCAL constante | 0,138 | 0,163 | 0,163 | 0,163 |
| Mezcla estática 50/50 | 0,098 | 0,058 | 0,045 | 0,003 |
| Periodo 20 | 0,125 | 0,048 | 0,015 | 0,005 |
| Periodo 40 | 0,118 | 0,055 | 0,005 | 0,005 |
| Periodo 80 | 0,102 | 0,060 | 0,025 | 0,005 |
| Periodo 160 | 0,077 | 0,040 | 0,022 | 0,005 |
| Periodo 320 | 0,147 | 0,080 | 0,043 | 0,028 |
| Periodo 640 | 0,138 | 0,125 | 0,060 | 0,072 |

La perturbación inicial equivale a una media de 0,05 bits por célula en el conjunto de 40 células. El periodo 640 conserva una diferencia final algo superior a la inicial, mientras que los periodos más cortos la amortiguan casi por completo. Sin embargo, no aparece un pico de respuesta nítido que permita identificar una frecuencia resonante, y la respuesta sigue siendo menor que con XOR constante.

## 5. Veredicto

**No se ha detectado amplificación resonante robusta en esta primera implementación.**

Sí se observan dos comportamientos:
1. XOR permite que una perturbación se propague y persista principalmente dentro del grupo original.
2. La transformación contextual tiende a amortiguar perturbaciones; la modulación lenta conserva más diferencia residual que la rápida, pero no muestra un máximo resonante claro.

Esto no descarta la amplificación paramétrica como línea de investigación. Indica que la mezcla periódica entre estas dos reglas, con estos parámetros y esta población, no basta para producir una respuesta resonante demostrable.

## 6. Límites

- Diez semillas; métricas descriptivas.
- Una amplitud y una forma de modulación.
- Una sola magnitud de perturbación: dos bits.
- La modulación se aplica a la probabilidad de elegir entre dos transformaciones discretas; es una analogía operacional, no una ecuación de campo físico.
- No se ha modulado todavía una variable interna continua de excitabilidad o ganancia.
- No hay acoplamiento información-movimiento en esta prueba, precisamente para evitar confundir transmisión con cambios en los encuentros.

## 7. Próximo paso

Antes de declarar cerrada B, conviene explorar una variable de ganancia continua y su modulación, manteniendo controles emparejados. Si no aparece amplificación selectiva reproducible, se conservará el resultado negativo y se pasará a estudiar retroacción en C sin forzar resonancia.

**Integridad:** no se modificaron los motores originales ni la transformación XOR de referencia.
