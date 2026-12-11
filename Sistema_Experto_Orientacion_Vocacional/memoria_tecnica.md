# Memoria técnica

## Arquitectura
La aplicación se divide en tres capas:
1. **Interfaz (`gui/app.py`)**: navegación, cuestionario y visualización.
2. **Base de conocimiento (`models/knowledge_base.py`)**: preguntas, áreas y reglas.
3. **Motor de inferencia (`services/inference_engine.py`)**: evaluación de condiciones y clasificación.

## Flujo de inferencia
1. El usuario responde 12 preguntas con valores 0, 1, 2 o 3.
2. El motor comprueba cada regla.
3. Si todas las condiciones de una regla se cumplen, la regla se activa.
4. Se contabilizan las reglas activadas y se calcula una puntuación gradual.
5. Se muestran hasta tres áreas con ejemplos de carreras y explicación.

## Reglas de producción
- R1: matemáticas ≥ 2 y tecnología ≥ 2 → Tecnología e Ingeniería.
- R2: investigación ≥ 2 y salud ≥ 2 → Ciencias de la Salud.
- R3: ayuda ≥ 2 y enseñanza ≥ 2 → Ciencias Sociales y Educación.
- R4: creatividad ≥ 2 y comunicación ≥ 2 → Arte, Diseño y Comunicación.
- R5: organización ≥ 2 y negocios ≥ 2 → Negocios y Administración.
- R6: naturaleza ≥ 2 e investigación ≥ 1 → Ciencias Naturales y Medio Ambiente.
- R7: mecánica ≥ 2 y matemáticas ≥ 1 → Tecnología Aplicada.
- R8: comunicación ≥ 2 y organización ≥ 1 → Derecho y Humanidades.

## Limitaciones
Las reglas son heurísticas educativas, no pruebas psicométricas. Se recomienda ampliar la base de conocimiento y validar resultados con un profesional de orientación.
