"""Motor de inferencia sencillo basado en reglas de producción IF-THEN."""
from models.knowledge_base import AREAS, RULES

def evaluate(answers):
    """Evalúa respuestas 0..3 y devuelve áreas ordenadas y reglas activadas."""
    scores = {key: 0 for key in AREAS}
    activated = []
    for rule in RULES:
        if all(answers.get(fact, 0) >= threshold for fact, threshold in rule["conditions"]):
            activated.append(rule)
            scores[rule["area"]] += 1

    # Las respuestas también aportan puntuación gradual para evitar resultados vacíos
    # cuando el perfil no cumple completamente ninguna regla.
    for key, area in [
        ("matematicas", "tecnologia"), ("tecnologia", "tecnologia"),
        ("investigacion", "salud"), ("salud", "salud"),
        ("ayuda", "social"), ("ensenanza", "social"),
        ("creatividad", "creatividad"), ("comunicacion", "creatividad"),
        ("organizacion", "negocios"), ("negocios", "negocios"),
        ("naturaleza", "naturaleza"), ("mecanica", "aplicada"),
    ]:
        scores[area] += answers.get(key, 0) / 6

    # Comunicación y organización también informan humanidades.
    scores["humanidades"] += answers.get("comunicacion", 0) / 4
    scores["humanidades"] += answers.get("organizacion", 0) / 8

    ordered = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    results = []
    for key, score in ordered[:3]:
        if score <= 0:
            continue
        info = AREAS[key]
        results.append({
            "key": key,
            "name": info["name"],
            "score": round(score, 2),
            "careers": info["careers"],
            "description": info["description"],
        })
    return {"results": results, "rules": activated, "scores": scores}
