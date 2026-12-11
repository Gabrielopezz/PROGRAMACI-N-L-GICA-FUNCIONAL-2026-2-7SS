# Ontología del Sistema Experto de Orientación Vocacional

## Conceptos
- **Usuario:** persona que responde el cuestionario.
- **Interés:** preferencia expresada hacia una actividad.
- **Respuesta:** valor numérico de 0 a 3 asignado a una pregunta.
- **Regla de producción:** condición IF que, al cumplirse, activa una conclusión THEN.
- **Área profesional:** agrupación de campos laborales relacionados.
- **Carrera:** ejemplo de programa académico asociado a un área.
- **Resultado:** conjunto ordenado de áreas sugeridas y reglas activadas.

## Relaciones
- Usuario responde Pregunta.
- Pregunta mide Interés.
- Respuesta asigna puntuación a Interés.
- Regla evalúa Respuestas.
- Regla recomienda Área profesional.
- Área profesional contiene Carreras.
- Sistema genera Resultado.

## Representación
```text
Usuario
  └── responde → Preguntas
                    └── mide → Intereses
                                  └── recibe → Puntuación (0..3)
Reglas IF–THEN
  └── evalúan → Puntuaciones
        └── activan → Áreas profesionales
              └── contienen → Carreras
Sistema experto
  └── produce → Resultado orientativo
```

## Predicados ilustrativos
- `respuesta(usuario, interes, puntuacion)`
- `cumple_regla(usuario, regla)`
- `recomienda(regla, area)`
- `incluye_carrera(area, carrera)`
