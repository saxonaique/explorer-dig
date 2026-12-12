# Experimento D-001 — configuraciones localizadas: información, retroacción y persistencia

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** campaña comparativa ejecutada; aparecen propiedades parciales de configuración, pero no una entidad emergente completa.

## 1. Pregunta

¿La combinación de transformación informacional contextual (A) y retroacción local (C) permite que aparezcan configuraciones que sean a la vez espacialmente localizadas, informacionalmente coherentes y persistentes?

## 2. Cuatro condiciones

Se comparan:
1. XOR sin retroacción.
2. CTX-LOCAL sin retroacción.
3. XOR con retroacción local de ganancia 1.
4. CTX-LOCAL con retroacción local de ganancia 1.

Se mantienen 40 células, 16 bits, población fija, diez semillas y 1.200 pasos. La actividad local se genera con la regla refinada de C-001: pulso 0,02 por fracción de bits cambiados, disipación 0,95 y difusión 0,05. La retroacción modifica únicamente la atracción espacial.

La persistencia se mide comparando los grupos de al menos tres células en snapshots consecutivos separados por 100 pasos. Para cada grupo se busca su mejor coincidencia posterior mediante Jaccard, ponderada por tamaño. Es una medida de continuidad de composición, no una identidad perfecta uno-a-uno.

## 3. Resultados al paso 1.200

Medias de diez semillas:

| Variante | Componentes | Jaccard consecutivo | Hamming dentro del grupo | Hamming entre grupos | Estados únicos | Actividad media |
|---|---:|---:|---:|---:|---:|---:|
| XOR, sin retroacción | 13,4 | 0,742 | 7,957 | 7,973 | 40,0 | 0,609 |
| CTX-LOCAL, sin retroacción | 13,4 | 0,742 | 0,057 | 7,631 | 10,5 | 0,011 |
| XOR, con retroacción | 11,5 | 0,805 | 7,962 | 8,016 | 40,0 | 0,604 |
| CTX-LOCAL, con retroacción | 13,5 | 0,747 | 0,122 | 7,572 | 10,8 | 0,011 |

## 4. Qué aparece

### CTX-LOCAL: identidad informacional localizada

Con CTX-LOCAL, las células que pertenecen al mismo componente espacial terminan con estados casi idénticos: Hamming medio 0,057 bits, frente a 7,631 entre componentes. La población pasa de 40 estados únicos iniciales a unos 10,5 estados únicos de media.

Esto sí constituye una configuración informacional local diferenciada del exterior. Sin embargo, la continuidad de sus miembros entre snapshots es moderada (Jaccard 0,742), no una identidad inmutable.

### XOR + retroacción: mayor persistencia espacial

La retroacción aumenta la persistencia media de los grupos de 0,742 a 0,805 y reduce el número medio de componentes de 13,4 a 11,5. Pero no genera semejanza informacional: Hamming dentro de grupos sigue alrededor de ocho bits.

### La combinación no suma automáticamente ambos efectos

CTX-LOCAL + retroacción no mejora la persistencia espacial frente a CTX-LOCAL sin retroacción. La razón observable es que CTX-LOCAL reduce mucho la magnitud de los cambios informacionales: la actividad media del campo cae a aproximadamente 0,011, frente a 0,604 en XOR con retroacción. Como el pulso de C depende de los bits modificados, la transformación contextual deja una señal demasiado débil para activar la misma retroacción espacial.

Este resultado es importante: los mecanismos A y C no son independientes. La transformación informacional determina cuánta actividad alimenta el campo de retroacción.

## 5. Veredicto

**Aparecen dos propiedades parciales, pero todavía no una configuración que reúna todos los requisitos.**

- CTX-LOCAL produce configuraciones informacionalmente coherentes y espacialmente localizadas.
- La retroacción con XOR favorece grupos espaciales más persistentes.
- La combinación directa no reúne ambos efectos, porque la transformación contextual reduce la señal que alimenta la retroacción.

Por tanto, el campo ya genera patrones locales diferenciados y persistentes en sentido parcial, pero no hemos demostrado todavía objetos autónomos con identidad estable, actividad propia y capacidad de producir nuevas configuraciones.

## 6. Limitaciones

- Diez semillas y 1.200 pasos.
- La medida de persistencia usa mejor coincidencia Jaccard y puede asignar el mismo grupo posterior como mejor coincidencia a más de un grupo anterior tras una fusión.
- La población sigue fija: no se crean células ni nuevos portadores.
- La similitud informacional depende de una regla de mayoría contextual explícita.
- La actividad de retroacción depende de la magnitud de cambio de bits; CTX-LOCAL la reduce drásticamente.

## 7. Siguiente paso

Antes de introducir reproducción o nuevas células, conviene probar una retroacción que registre la ocurrencia de una interacción además de la magnitud del cambio. Así se podrá comprobar si una configuración coherente puede seguir influyendo en el campo incluso cuando sus estados dejan de cambiar mucho.

Después podremos estudiar si los grupos se dividen, fusionan y generan configuraciones nuevas sin programar esas formas de antemano.

## 8. Artefactos

- Código reproducible: experiments/field_cellular/experiment_D_localized_configurations.py.
- Resultados por semilla y snapshots: results/field-cellular/experiment_D_001.json.

**Integridad:** no se modificaron los motores originales de Explorer.
