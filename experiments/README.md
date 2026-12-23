# Evaluación de SemantiQ

El objetivo es comprobar si el enfoque semántico supera al léxico en precisión, exhaustividad y F1 al detectar paráfrasis en propuestas de protocolo en español. El equipo evaluará ambos enfoques sobre los mismos pares de fragmentos etiquetados.

## Organización

| Carpeta | Uso previsto |
| --- | --- |
| `datasets/raw/` | Documentos originales de uso autorizado. |
| `datasets/processed/` | Fragmentos con identificadores de origen y posición. |
| `datasets/labeled/` | Pares etiquetados con su partición y criterio de anotación. |
| `notebooks/` | Exploración de los datos y análisis de errores. |
| `baselines/` | Comparador léxico propuesto con TF-IDF y similitud coseno. |
| `evaluation/` | Evaluación de ambos enfoques con las mismas métricas. |
| `configs/` | Versiones del modelo y del corpus, semilla y parámetros de cada ejecución. |
| `results/` | Métricas en `metrics/`, gráficas en `figures/` e informes en `reports/`. |

## Protocolo de evaluación propuesto

1. Separar los documentos por origen antes de formar los pares de entrenamiento, validación y prueba. Mantener cada documento y sus reescrituras en la misma partición para evitar fugas de información.
2. Incluir paráfrasis y ejemplos negativos que compartan tema o vocabulario. Registrar cómo se asignaron las etiquetas y cómo se resolvieron los desacuerdos.
3. Ajustar el vocabulario de TF-IDF con entrenamiento. Reutilizar los módulos del backend para evaluar `multilingual-E5-base`. Elegir los umbrales de cada método con validación y congelar las configuraciones antes de la prueba.
4. Comparar precisión, exhaustividad (*recall*) y F1 sobre la prueba reservada. Registrar la matriz de confusión, el número de pares, la configuración y la revisión de Git de cada ejecución.

Las coincidencias orientan la revisión académica. La decisión sobre plagio corresponde a las personas que revisan el protocolo.

## Datos privados

Mantener los documentos, las etiquetas, los vectores y los resultados detallados fuera de Git. Usar únicamente material autorizado y evitar incluir fragmentos personales en configuraciones o salidas de notebooks. Revisar cualquier informe antes de compartirlo.
