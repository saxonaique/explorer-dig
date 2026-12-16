# Registro de estado y auditoría crítica del campo informacional celular

**Proyecto:** campo informacional celular experimental  
**Responsable científico:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Tipo de documento:** consolidación de estado, revisión estática y trazabilidad  
**Alcance:** materiales archivados hasta D-004 y resultados posteriores comunicados en conversación.

## 1. Propósito del campo

El campo se construye como laboratorio experimental para investigar si interacciones informacionales y espaciales pueden producir configuraciones localizadas no prescritas de antemano, y si esas configuraciones pueden adquirir identidad, persistencia, capacidad de recuperación e interacción con otras configuraciones.

El objetivo no es simular una forma conocida ni demostrar de antemano una teoría. Las reglas son mecanismos experimentales provisionales.

## 2. Estado documental verificable en esta rama

La rama contiene la línea experimental desde el motor celular inicial hasta el programa A–D y D-004. El índice `docs/README.md` enumera los informes, scripts y resultados de las etapas anteriores.

Punto de referencia principal:
- `docs/ESTADO_CAMPO_INFORMACIONAL_A_B_C_D_001.md`
- `docs/EXPERIMENTO_D_004_PROTOOBJETOS.md`
- `experiments/field_cellular/experiment_D_object_candidates.py`
- `results/field-cellular/experiment_D_004.json`

D-004 es el último hito de proto-objetos con código, resultados y documentación enlazados en el índice inspeccionado.

## 3. Hallazgo comunicado por D-004

El informe D-004 describe trayectorias candidatas en las que componentes espaciales de al menos tres células muestran:
- coherencia informacional interna alta;
- diferencia informacional respecto al exterior;
- continuidad temporal;
- seguimiento entre observaciones mediante correspondencia Jaccard.

El resultado archivado comunica candidatos en 8 de 10 semillas, con 9 trayectorias por condición de retroacción.

Interpretación prudente: son candidatos operacionales a proto-objetos, no objetos autónomos demostrados.

## 4. Auditoría estática de D-004

Se recuperaron y examinaron el script, el JSON de resultados y el informe. Esta revisión permite evaluar la correspondencia documental y la lógica visible del código, pero **no constituye una reproducción computacional independiente completa**.

### 4.1 Discrepancia en la duración mínima

El informe describe persistencia durante al menos cuatro snapshots separados por 100 pasos y lo expresa como 400 pasos. Cuatro observaciones consecutivas, por ejemplo en 300, 400, 500 y 600, abarcan 300 pasos entre la primera y la última observación. Debe aclararse si el criterio pretendido es cuatro intervalos (cinco snapshots) o cuatro snapshots (tres intervalos).

Esta discrepancia afecta a la duración mínima declarada, no demuestra por sí sola que los candidatos sean inexistentes.

### 4.2 CTX-LOCAL incorpora consenso

La transformación contextual implementada es una regla de mayoría bit a bit:

`new = (a & b) | (a & context) | (b & context)`

Por construcción, favorece que el estado resultante coincida con el valor compartido por al menos dos de las tres entradas. Por tanto, la coherencia informacional observada bajo CTX-LOCAL no debe describirse como una emergencia independiente de la regla: el operador introduce un sesgo explícito hacia el consenso local.

Esto no invalida el experimento. Define una pregunta más precisa: ¿qué propiedades adicionales aparecen cuando una regla local de consenso se integra con movimiento, encuentros, persistencia y perturbaciones?

### 4.3 Identidad y seguimiento espacial

La correspondencia entre grupos sucesivos mediante Jaccard permite seguir configuraciones cuya composición cambia. Sin embargo, la continuidad de un componente espacial no equivale por sí sola a continuidad de identidad informacional o funcional.

Conviene mantener separadas estas medidas:
- persistencia de localización;
- persistencia de composición;
- coherencia de estados;
- continuidad de procedencia informacional;
- recuperación contrafactual frente a una rama control;
- comportamiento causal frente al exterior.

## 5. Estado de D-005 a D-010 comunicados posteriormente

En conversaciones posteriores se describieron pruebas de perturbación, recuperación, retirada temporal de CTX-LOCAL, restricciones de interacción interna e influencia sobre el exterior. Se comunicaron resultados bajo las etiquetas D-005 a D-010.

**Estado de verificación en este repositorio: pendiente.**

En la inspección realizada no se localizaron scripts, datos de resultados ni informes D-005 a D-010 en el índice documental recuperado. Las cifras comunicadas en conversación no se incorporan aquí como resultados reproducidos ni validados.

En particular:
- No se afirma que los resultados de recuperación 7/8, 8/8 u otras proporciones estén reproducidos independientemente.
- No se afirma que las pruebas de aislamiento, interacción restringida o influencia exterior estén verificadas por scripts archivados.
- No se asigna a D-010 un resultado experimental definitivo.

Antes de utilizar estas cifras como evidencia, deben recuperarse los scripts exactos, fijarse las semillas y parámetros, registrar los estados RNG y reproducir las ramas control/intervención.

## 6. Corrección de la afirmación de reproducción independiente

Una revisión anterior en conversación describió D-004 como reproducido localmente y ofreció medias numéricas de esa supuesta ejecución. En esta auditoría no se conserva un registro verificable de esa ejecución independiente (script ejecutado, entorno, salida íntegra y comparación automática con el JSON).

Por integridad documental, **esas cifras de reproducción no se consideran confirmadas y no deben citarse como una reproducción independiente**. Lo que sí se ha realizado y puede sostenerse en este registro es la inspección estática de los archivos recuperados y la detección de la discrepancia temporal descrita arriba.

## 7. Controles críticos recomendados

Estos controles se proponen para las siguientes campañas. No se afirma que ya se hayan ejecutado.

### Control A — agrupación espacial sin consenso informacional
Mantener la dinámica espacial y sustituir CTX-LOCAL por una regla de referencia como XOR. Determinar si persisten los grupos geométricos mientras desaparece la coherencia informacional.

### Control B — permutación de estados
Mantener las posiciones y permutar los estados entre células. Comprobar si la coherencia depende de la asociación entre estado y localización, o si se explica por la geometría.

### Control C — contexto no local
Comparar contexto local con contexto global o aleatorio, manteniendo constantes las demás condiciones. Esto evalúa si la localidad del contexto es causalmente importante.

### Control D — identidad contrafactual
Clonar el estado completo y los generadores aleatorios antes de la intervención. Comparar identidad original, coherencia, composición y respuesta del grupo frente a una rama control. Evitar confundir convergencia a un estado común con recuperación del estado original.

### Control E — encuentro entre dos grupos
Comparar encuentros entre dos configuraciones informacionalmente coherentes con encuentros entre grupos geométricos de control sin coherencia informacional. Medir transferencia informacional, cambios internos, composición, separación, fusión y aparición de configuraciones nuevas. No imponer ninguno de estos resultados.

## 8. Recomendación para la siguiente etapa

No prolongar indefinidamente las pruebas de estabilidad de un único grupo. La siguiente pregunta de investigación debe ser si dos configuraciones localizadas interactúan de manera diferente a dos agrupaciones espaciales sin organización informacional.

El experimento de encuentro entre dos proto-objetos debe incluir:
1. caracterización previa de identidad y coherencia de ambos grupos;
2. control geométrico sin coherencia informacional;
3. seguimiento de estados y composición antes, durante y después del encuentro;
4. medida de transferencia de información;
5. control de CTX-LOCAL para separar el efecto del operador de las propiedades colectivas;
6. varias semillas y resultados por semilla.

## 9. Veredicto

- **Conservado:** D-004 como evidencia comunicada y archivada de candidatos informacionalmente coherentes y persistentes.
- **Matizado:** la coherencia está condicionada por un operador CTX-LOCAL que implementa consenso.
- **Pendiente:** discrepancia entre snapshots y duración mínima declarada.
- **No validado aquí:** reproducción computacional independiente de D-004 y resultados D-005 a D-010.
- **Siguiente paso:** comparar la interacción entre dos proto-objetos con un control de simples agrupaciones espaciales.

**Integridad:** este documento registra límites de verificación. No añade resultados simulados ni modifica motores o resultados históricos.
