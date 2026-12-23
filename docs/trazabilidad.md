# Trazabilidad de los módulos de SemantiQ

El documento técnico del TT 2027-A033 define las reglas de negocio (RN) y los requerimientos funcionales (RF) en las páginas 105–125, los casos de uso (CU) en las páginas 173–243 y las interfaces en las páginas 258–260.

Las pantallas actuales son de demostración. La tabla relaciona cada pantalla con su módulo previsto en el backend y propone una prueba de aceptación por etapa. Los rangos son inclusivos.

| Etapa | Pantalla en `frontend/src/modules/` | Paquete en `backend/app/modules/` | RF | RN | CU |
| --- | --- | --- | --- | --- | --- |
| Recepción | `Reception.tsx` | `recepcion/` | RF-RPD-01 a 05 | RN-RPD-01 a 06 | CU-RPD-01 a 06 |
| Procesamiento | `Processing.tsx` | `procesamiento/` | RF-ELPT-01 a 06 | RN-ELPT-01 a 07 | CU-ELPT-01 a 07 |
| Representación | `Representation.tsx` | `representacion/` | RF-RS-01 a 04 | RN-RS-01 a 07 | CU-RS-01 a 08 |
| Similitud | `Similarity.tsx` | `similitud/` | RF-SS-01 a 05 | RN-SS-01 a 08 | CU-SS-01 a 05 |
| Resultados | `Results.tsx` | `resultados/` | RF-VR-01 a 06 | RN-VR-01 a 05 | CU-VR-01 a 04 |

## Criterios de aceptación propuestos

1. **Recepción (CU-RPD-02).** Un PDF protegido con contraseña se rechaza aunque su nombre parezca válido. La interfaz explica el motivo y el archivo no llega a extracción.
2. **Procesamiento (CU-ELPT-04).** En un PDF con bibliografía seguida de anexos, la extracción excluye las referencias del análisis y conserva el texto de los anexos.
3. **Representación (CU-RS-02).** A partir de cada vector se recuperan el documento, el fragmento y su posición original, incluso al procesar fragmentos por lotes.
4. **Similitud (CU-SS-02).** Si falta un umbral vigente aprobado, el sistema detiene la identificación de pares y registra la incidencia. La [evaluación experimental](../experiments/README.md) define cómo calibrar ese umbral.
5. **Resultados (CU-VR-03).** Al seleccionar dos coincidencias distintas, una persona autorizada ve los textos y posiciones correspondientes a cada par. Una similitud alta requiere revisión humana.
