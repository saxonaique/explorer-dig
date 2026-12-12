# Registro crítico de las pruebas preliminares de perturbación informacional

**Proyecto:** campo informacional celular experimental  
**Estado:** antecedente provisional; no reproducido independientemente  
**Responsable:** JMPR

## Pregunta

¿Una perturbación pequeña en una célula puede transmitirse dentro de su agrupación, alcanzar otras agrupaciones o modificar la dinámica del campo?

## Diseño comunicado en la fase previa

Se describió una intervención en el paso 2.400: cambiar dos bits del estado de una célula perteneciente a un grupo espacial de al menos cuatro integrantes y comparar una continuación intervenida con un control iniciado desde el mismo estado.

Se comunicaron dos resultados distintos:
1. En una primera prueba, la variante con acoplamiento información-movimiento parecía producir divergencia informacional extensa.
2. Al corregir la selección de parejas mediante prioridades aleatorias estables, se comunicó que la perturbación se extendía principalmente dentro del grupo original y apenas alcanzaba las células externas.

## Problema metodológico identificado

La primera implementación seleccionaba parejas mediante índices de una lista de candidatos espaciales. Una pequeña modificación de posiciones podía cambiar la composición y el orden de esa lista, alterando qué parejas eran elegidas. La divergencia entre trayectorias podía deberse a esta discontinuidad de selección y no a una propagación informacional robusta.

La prueba posterior intentó estabilizar la prioridad aleatoria de cada pareja. Sin embargo, no se ha localizado en el repositorio un script completo, snapshots, estados RNG y resultados por semilla que permitan reproducir ambas campañas.

## Estado de evidencia

No se consolidan los porcentajes comunicados anteriormente como resultados validados. Se conservan como observaciones preliminares que motivan una campaña nueva.

## Requisitos para repetir correctamente

- Guardar un snapshot completo del estado del campo y todos los generadores aleatorios.
- Clonar el snapshot para control e intervención.
- Registrar las parejas elegibles y las parejas seleccionadas en cada paso.
- Usar prioridades aleatorias deterministas asociadas a IDs de pareja, no índices de una lista variable.
- Ejecutar un control de encuentros fijados y otro de encuentros dinámicos.
- Medir por separado diferencias informacionales, geométricas y de selección de encuentros.
- Publicar resultados por semilla y verificar que una réplica no intervenida reproduce exactamente el control.

## Conclusión

La perturbación es una pregunta válida, pero las cifras anteriores no deben utilizarse como evidencia firme hasta completar una reproducción independiente. El nuevo programa A–D incorporará estas precauciones desde su diseño.
