# Sistema Experto de Orientación Vocacional

Aplicación de escritorio académica desarrollada en Python con CustomTkinter.

## Funciones
- Interfaz gráfica con menú lateral.
- Cuestionario de 12 preguntas con escala de 0 a 3.
- Motor de inferencia con 8 reglas IF–THEN.
- Resultados con hasta 3 áreas sugeridas y carreras relacionadas.
- Explicación de las reglas activadas.
- Pantalla para consultar la base de conocimiento.

## Requisitos
- Python 3.10 o posterior.
- Windows, macOS o Linux con entorno gráfico.

## Instalación en Windows / PowerShell
Abre PowerShell en esta carpeta y ejecuta:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Si PowerShell bloquea la activación del entorno, puedes ejecutar directamente:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Si `python` no se reconoce, prueba `py` en lugar de `python`.

## Estructura
- `main.py`: inicia la aplicación.
- `gui/app.py`: interfaz gráfica.
- `models/knowledge_base.py`: preguntas, áreas y reglas.
- `services/inference_engine.py`: motor de inferencia.

## Escala de respuesta
0 = Nada, 1 = Un poco, 2 = Bastante, 3 = Mucho.

## Nota académica
Las sugerencias son orientativas, no un diagnóstico ni una decisión definitiva de carrera. La base de conocimiento es documental y las reglas requieren evaluación con orientadores vocacionales para considerarse validadas.
