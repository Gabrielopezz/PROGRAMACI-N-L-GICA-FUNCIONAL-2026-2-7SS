"""Preguntas y reglas de la base de conocimiento del sistema experto."""

AREAS = {
    "tecnologia": {
        "name": "Tecnología e Ingeniería",
        "careers": ["Ingeniería en Software", "Ingeniería en Sistemas", "Ciencia de Datos", "Ciberseguridad"],
        "description": "Resolver problemas mediante tecnología, lógica y herramientas digitales."
    },
    "salud": {
        "name": "Ciencias de la Salud",
        "careers": ["Medicina", "Enfermería", "Nutrición", "Psicología"],
        "description": "Comprender el bienestar humano y contribuir al cuidado de las personas."
    },
    "social": {
        "name": "Ciencias Sociales y Educación",
        "careers": ["Pedagogía", "Trabajo Social", "Educación", "Sociología"],
        "description": "Acompañar, enseñar y comprender a las personas y comunidades."
    },
    "creatividad": {
        "name": "Arte, Diseño y Comunicación",
        "careers": ["Diseño Gráfico", "Comunicación", "Diseño Digital", "Publicidad"],
        "description": "Crear ideas y comunicar mensajes mediante recursos visuales y expresivos."
    },
    "negocios": {
        "name": "Negocios y Administración",
        "careers": ["Administración", "Contabilidad", "Mercadotecnia", "Finanzas"],
        "description": "Organizar recursos, analizar información y apoyar decisiones empresariales."
    },
    "naturaleza": {
        "name": "Ciencias Naturales y Medio Ambiente",
        "careers": ["Biología", "Ciencias Ambientales", "Biotecnología", "Agronomía"],
        "description": "Investigar la naturaleza, los seres vivos y el cuidado del entorno."
    },
    "aplicada": {
        "name": "Tecnología Aplicada",
        "careers": ["Ingeniería Mecánica", "Mecatrónica", "Electromecánica", "Mantenimiento Industrial"],
        "description": "Diseñar, comprender y mejorar sistemas, máquinas y procesos técnicos."
    },
    "humanidades": {
        "name": "Derecho y Humanidades",
        "careers": ["Derecho", "Relaciones Internacionales", "Historia", "Filosofía"],
        "description": "Analizar la sociedad, argumentar y comprender normas, ideas y cultura."
    }
}

QUESTIONS = [
    ("matematicas", "¿Qué tanto disfrutas resolver problemas matemáticos o lógicos?", "Tecnología e Ingeniería"),
    ("tecnologia", "¿Qué tanto te interesa usar o aprender herramientas tecnológicas?", "Tecnología e Ingeniería"),
    ("investigacion", "¿Qué tanto te gusta investigar, observar y buscar explicaciones?", "Ciencias e Investigación"),
    ("salud", "¿Qué tanto te interesa el cuidado de la salud y el bienestar?", "Ciencias de la Salud"),
    ("ayuda", "¿Qué tanto disfrutas ayudar a otras personas a resolver dificultades?", "Social y Educación"),
    ("ensenanza", "¿Qué tanto te gusta explicar temas o enseñar a otras personas?", "Social y Educación"),
    ("creatividad", "¿Qué tanto disfrutas crear, dibujar o proponer ideas originales?", "Arte y Diseño"),
    ("comunicacion", "¿Qué tanto te gusta comunicar ideas, hablar o escribir?", "Comunicación y Humanidades"),
    ("organizacion", "¿Qué tanto te gusta organizar actividades, datos o recursos?", "Negocios y Administración"),
    ("negocios", "¿Qué tanto te interesa emprender, administrar o analizar negocios?", "Negocios y Administración"),
    ("naturaleza", "¿Qué tanto te interesa la naturaleza, los animales o el ambiente?", "Ciencias Naturales"),
    ("mecanica", "¿Qué tanto te interesa comprender cómo funcionan máquinas o dispositivos?", "Tecnología Aplicada"),
]

# Cada regla es una condición IF-THEN. Los umbrales son puntuaciones de 0 a 3.
RULES = [
    {"id": "R1", "if": "matematicas >= 2 AND tecnologia >= 2", "then": "Tecnología e Ingeniería", "area": "tecnologia",
     "conditions": [("matematicas", 2), ("tecnologia", 2)]},
    {"id": "R2", "if": "investigacion >= 2 AND salud >= 2", "then": "Ciencias de la Salud", "area": "salud",
     "conditions": [("investigacion", 2), ("salud", 2)]},
    {"id": "R3", "if": "ayuda >= 2 AND ensenanza >= 2", "then": "Ciencias Sociales y Educación", "area": "social",
     "conditions": [("ayuda", 2), ("ensenanza", 2)]},
    {"id": "R4", "if": "creatividad >= 2 AND comunicacion >= 2", "then": "Arte, Diseño y Comunicación", "area": "creatividad",
     "conditions": [("creatividad", 2), ("comunicacion", 2)]},
    {"id": "R5", "if": "organizacion >= 2 AND negocios >= 2", "then": "Negocios y Administración", "area": "negocios",
     "conditions": [("organizacion", 2), ("negocios", 2)]},
    {"id": "R6", "if": "naturaleza >= 2 AND investigacion >= 1", "then": "Ciencias Naturales y Medio Ambiente", "area": "naturaleza",
     "conditions": [("naturaleza", 2), ("investigacion", 1)]},
    {"id": "R7", "if": "mecanica >= 2 AND matematicas >= 1", "then": "Tecnología Aplicada", "area": "aplicada",
     "conditions": [("mecanica", 2), ("matematicas", 1)]},
    {"id": "R8", "if": "comunicacion >= 2 AND organizacion >= 1", "then": "Derecho y Humanidades", "area": "humanidades",
     "conditions": [("comunicacion", 2), ("organizacion", 1)]},
]
