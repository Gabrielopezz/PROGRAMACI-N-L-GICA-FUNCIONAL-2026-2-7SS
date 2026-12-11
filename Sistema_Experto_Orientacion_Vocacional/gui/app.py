import customtkinter as ctk
from tkinter import messagebox
from models.knowledge_base import QUESTIONS
from services.inference_engine import evaluate

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

NAVY = "#14243A"
NAVY_LIGHT = "#203852"
BLUE = "#2D6CDF"
BG = "#F3F6FA"
TEXT = "#1B2A3A"
MUTED = "#68788B"
WHITE = "#FFFFFF"

class VocationalApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Experto | Orientación Vocacional")
        self.geometry("1180x760")
        self.minsize(1000, 650)
        self.configure(fg_color=BG)
        self.answers = {}
        self.question_index = 0
        self.selected_value = ctk.IntVar(value=-1)
        self.current_page = None

        self.sidebar = ctk.CTkFrame(self, width=235, fg_color=NAVY, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=22, pady=(28, 30))
        ctk.CTkLabel(brand, text="OV", width=44, height=44, corner_radius=12,
                     fg_color=BLUE, text_color=WHITE, font=ctk.CTkFont(size=20, weight="bold")).pack(side="left")
        brand_text = ctk.CTkFrame(brand, fg_color="transparent")
        brand_text.pack(side="left", padx=12)
        ctk.CTkLabel(brand_text, text="ORIENTA", text_color=WHITE,
                     font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(brand_text, text="SISTEMA EXPERTO", text_color="#AAB9CC",
                     font=ctk.CTkFont(size=9, weight="bold")).pack(anchor="w")

        ctk.CTkLabel(self.sidebar, text="MENÚ PRINCIPAL", text_color="#8295AA",
                     font=ctk.CTkFont(size=10, weight="bold")).pack(anchor="w", padx=24, pady=(0, 10))
        self.nav_buttons = {}
        for key, label in [("home", "⌂   Inicio"), ("about", "ⓘ   Acerca del proyecto")]:
            btn = ctk.CTkButton(self.sidebar, text=label, anchor="w", height=44,
                                fg_color="transparent", hover_color=NAVY_LIGHT,
                                text_color="#DCE5EF", font=ctk.CTkFont(size=13),
                                command=lambda page=key: self.navigate(page))
            btn.pack(fill="x", padx=14, pady=3)
            self.nav_buttons[key] = btn

        ctk.CTkFrame(self.sidebar, height=1, fg_color="#34485F").pack(fill="x", padx=22, pady=(24, 16))
        ctk.CTkLabel(self.sidebar, text="Herramienta académica de\norientación vocacional",
                     text_color="#AAB9CC", justify="left",
                     font=ctk.CTkFont(size=11)).pack(anchor="w", padx=24)

        self.main = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        self.main.pack(side="left", fill="both", expand=True)
        self.navigate("home")

    def navigate(self, page):
        self.current_page = page
        for key, btn in self.nav_buttons.items():
            btn.configure(fg_color=BLUE if key == page else "transparent")
        for child in self.main.winfo_children():
            child.destroy()
        if page == "home":
            self.show_home()
        else:
            self.show_about()

    def header(self, eyebrow, title, subtitle):
        top = ctk.CTkFrame(self.main, fg_color="transparent")
        top.pack(fill="x", padx=36, pady=(30, 22))
        ctk.CTkLabel(top, text=eyebrow.upper(), text_color=BLUE,
                     font=ctk.CTkFont(size=11, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(top, text=title, text_color=TEXT,
                     font=ctk.CTkFont(size=29, weight="bold")).pack(anchor="w", pady=(6, 4))
        ctk.CTkLabel(top, text=subtitle, text_color=MUTED,
                     font=ctk.CTkFont(size=13), wraplength=780, justify="left").pack(anchor="w")

    def card(self, parent, **kwargs):
        return ctk.CTkFrame(parent, fg_color=WHITE, corner_radius=16,
                            border_width=1, border_color="#E4EAF1", **kwargs)

    def show_home(self):
        self.header("Orientación vocacional", "Descubre áreas que conectan contigo",
                    "Explora tus intereses y habilidades para obtener sugerencias de áreas profesionales.")
        content = ctk.CTkFrame(self.main, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=36, pady=(0, 30))
        hero = self.card(content)
        hero.pack(fill="x", pady=(0, 18))
        inner = ctk.CTkFrame(hero, fg_color="transparent")
        inner.pack(fill="x", padx=28, pady=28)
        ctk.CTkLabel(inner, text="TU FUTURO COMIENZA CON\nCONOCERTE MEJOR",
                     text_color=TEXT, justify="left",
                     font=ctk.CTkFont(size=25, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(inner, text="Responde 12 preguntas sobre tus intereses y habilidades para conocer áreas profesionales que podrían relacionarse contigo.",
                     text_color=MUTED, justify="left",
                     font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(12, 20))
        ctk.CTkButton(inner, text="Comenzar orientación   →", height=46, width=220,
                      corner_radius=10, font=ctk.CTkFont(size=14, weight="bold"),
                      command=self.start_quiz).pack(anchor="w")
        stats = ctk.CTkFrame(content, fg_color="transparent")
        stats.pack(fill="x")
        for number, label in [("12", "Preguntas"), ("3", "Áreas sugeridas")]:
            box = self.card(stats)
            box.pack(side="left", fill="both", expand=True, padx=(0, 12))
            ctk.CTkLabel(box, text=number, text_color=BLUE,
                         font=ctk.CTkFont(size=28, weight="bold")).pack(anchor="w", padx=22, pady=(18, 0))
            ctk.CTkLabel(box, text=label, text_color=MUTED,
                         font=ctk.CTkFont(size=12)).pack(anchor="w", padx=22, pady=(0, 18))
        note = ctk.CTkLabel(content, text="Nota: los resultados son orientativos y no sustituyen una evaluación vocacional profesional.",
                            text_color=MUTED, font=ctk.CTkFont(size=11))
        note.pack(anchor="w", pady=(20, 0))

    def start_quiz(self):
        self.answers = {}
        self.question_index = 0
        self.show_question()

    def show_question(self):
        for child in self.main.winfo_children():
            child.destroy()
        q_index = self.question_index
        key, question, category = QUESTIONS[q_index]
        self.header("Cuestionario vocacional", "Cuéntanos sobre tus intereses",
                    "Selecciona la opción que mejor describa cuánto te interesa o disfrutas esta actividad.")
        wrap = ctk.CTkFrame(self.main, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=36, pady=(0, 28))
        top_card = self.card(wrap)
        top_card.pack(fill="x", pady=(0, 16))
        ctk.CTkLabel(top_card, text=f"PREGUNTA {q_index + 1:02d} DE {len(QUESTIONS)}",
                     text_color=BLUE, font=ctk.CTkFont(size=11, weight="bold")).pack(anchor="w", padx=24, pady=(22, 10))
        progress = ctk.CTkProgressBar(top_card, height=8, progress_color=BLUE, fg_color="#E8EDF4")
        progress.pack(fill="x", padx=24)
        progress.set((q_index + 1) / len(QUESTIONS))
        ctk.CTkLabel(top_card, text=f"{int((q_index + 1) / len(QUESTIONS) * 100)}% completado",
                     text_color=MUTED, font=ctk.CTkFont(size=11)).pack(anchor="e", padx=24, pady=(6, 18))

        qcard = self.card(wrap)
        qcard.pack(fill="both", expand=True)
        ctk.CTkLabel(qcard, text=category.upper(), text_color=MUTED,
                     font=ctk.CTkFont(size=11, weight="bold")).pack(anchor="w", padx=28, pady=(25, 8))
        ctk.CTkLabel(qcard, text=question, text_color=TEXT, wraplength=780,
                     justify="left", font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", padx=28, pady=(0, 20))
        self.selected_value = ctk.IntVar(value=self.answers.get(key, -1))
        options = [
            (0, "Nada", "No me interesa o casi nunca lo disfruto"),
            (1, "Un poco", "Tengo algo de interés"),
            (2, "Bastante", "Me interesa y lo disfruto"),
            (3, "Mucho", "Me apasiona o lo disfruto mucho"),
        ]
        for value, title, desc in options:
            rb = ctk.CTkRadioButton(qcard, text=f"{title}   —   {desc}",
                                    variable=self.selected_value, value=value,
                                    radiobutton_width=20, radiobutton_height=20,
                                    font=ctk.CTkFont(size=13), text_color=TEXT,
                                    fg_color=BLUE, hover_color=NAVY_LIGHT)
            rb.pack(anchor="w", padx=32, pady=9)

        footer = ctk.CTkFrame(wrap, fg_color="transparent")
        footer.pack(fill="x", pady=(16, 0))
        ctk.CTkButton(footer, text="← Anterior", width=130, height=42,
                      fg_color="#E6ECF3", hover_color="#D8E1EB", text_color=TEXT,
                      command=self.previous_question, state="normal" if q_index > 0 else "disabled").pack(side="left")
        ctk.CTkButton(footer, text="Siguiente →" if q_index < len(QUESTIONS)-1 else "Ver resultados",
                      width=170, height=42, corner_radius=10,
                      font=ctk.CTkFont(size=13, weight="bold"),
                      command=self.next_question).pack(side="right")

    def next_question(self):
        value = self.selected_value.get()
        if value < 0:
            messagebox.showwarning("Respuesta requerida", "Selecciona una opción para continuar.")
            return
        key = QUESTIONS[self.question_index][0]
        self.answers[key] = value
        if self.question_index < len(QUESTIONS) - 1:
            self.question_index += 1
            self.show_question()
        else:
            self.show_results()

    def previous_question(self):
        if self.question_index > 0:
            key = QUESTIONS[self.question_index][0]
            value = self.selected_value.get()
            if value >= 0:
                self.answers[key] = value
            self.question_index -= 1
            self.show_question()

    def show_results(self):
        outcome = evaluate(self.answers)
        for child in self.main.winfo_children():
            child.destroy()
        self.header("Tu perfil vocacional", "Resultados de orientación",
                    "Estas son las áreas profesionales que muestran mayor relación con tus intereses y respuestas.")
        body = ctk.CTkScrollableFrame(self.main, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=36, pady=(0, 20))
        if not outcome["results"]:
            ctk.CTkLabel(body, text="No se encontró una tendencia clara. Intenta responder nuevamente.",
                         text_color=TEXT, font=ctk.CTkFont(size=15)).pack(anchor="w", pady=20)
        for idx, result in enumerate(outcome["results"], start=1):
            card = self.card(body)
            card.pack(fill="x", pady=(0, 12))
            top = ctk.CTkFrame(card, fg_color="transparent")
            top.pack(fill="x", padx=22, pady=(18, 6))
            ctk.CTkLabel(top, text=f"{idx:02d}", width=36, height=36, corner_radius=10,
                         fg_color="#EAF1FF", text_color=BLUE,
                         font=ctk.CTkFont(size=15, weight="bold")).pack(side="left")
            ctk.CTkLabel(top, text=result["name"], text_color=TEXT,
                         font=ctk.CTkFont(size=18, weight="bold")).pack(side="left", padx=12)
            ctk.CTkLabel(card, text=result["description"], text_color=MUTED,
                         wraplength=790, justify="left", font=ctk.CTkFont(size=13)).pack(anchor="w", padx=22)
            ctk.CTkLabel(card, text="Carreras relacionadas: " + " • ".join(result["careers"]),
                         text_color=TEXT, wraplength=800, justify="left",
                         font=ctk.CTkFont(size=12)).pack(anchor="w", padx=22, pady=(10, 18))

        note = self.card(body)
        note.pack(fill="x", pady=(0, 12))
        ctk.CTkLabel(note, text="Un siguiente paso para explorar tu futuro",
                     text_color=TEXT, font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", padx=22, pady=(18, 8))
        ctk.CTkLabel(note, text="Investiga los planes de estudio, conoce las actividades de cada profesión y considera tus metas personales antes de tomar una decisión.",
                     text_color=MUTED, wraplength=820, justify="left",
                     font=ctk.CTkFont(size=12)).pack(anchor="w", padx=22, pady=(0, 18))
        ctk.CTkLabel(body, text="Recuerda: este resultado es orientativo y no sustituye una evaluación vocacional profesional.",
                     text_color=MUTED, wraplength=820, justify="left",
                     font=ctk.CTkFont(size=11)).pack(anchor="w", pady=(0, 10))
        actions = ctk.CTkFrame(body, fg_color="transparent")
        actions.pack(fill="x", pady=(8, 20))
        ctk.CTkButton(actions, text="Ir al inicio", height=42, width=145,
                      command=lambda: self.navigate("home")).pack(side="left", padx=(0, 10))
        ctk.CTkButton(actions, text="Realizar cuestionario nuevamente", height=42,
                      fg_color="#E6ECF3", hover_color="#D8E1EB", text_color=TEXT,
                      command=self.start_quiz).pack(side="left")

    def show_about(self):
        self.header("Información del proyecto", "Acerca del sistema",
                    "Sistema experto académico para explorar intereses y sugerir áreas vocacionales.")
        card = self.card(self.main)
        card.pack(fill="x", padx=36, pady=(0, 25))
        paragraphs = [
            ("Objetivo", "Apoyar una exploración inicial de intereses y posibles áreas profesionales mediante reglas de producción."),
            ("Método", "El usuario responde 12 preguntas sobre sus intereses y habilidades. Al finalizar, recibe sugerencias de áreas profesionales y ejemplos de carreras relacionadas."),
            ("Alcance", "Presenta hasta tres áreas y ejemplos de carreras relacionadas. No determina una carrera definitiva ni reemplaza una evaluación profesional."),
            ("Limitaciones", "La base de conocimiento es educativa y documental. Las reglas no han sido validadas clínicamente ni mediante entrevista formal con un especialista."),
            ("Tecnologías", "Python y CustomTkinter. No requiere conexión a internet ni base de datos.")
        ]
        for title, text in paragraphs:
            ctk.CTkLabel(card, text=title, text_color=BLUE,
                         font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=24, pady=(18, 4))
            ctk.CTkLabel(card, text=text, text_color=MUTED, wraplength=820,
                         justify="left", font=ctk.CTkFont(size=13)).pack(anchor="w", padx=24)
        ctk.CTkLabel(card, text="Proyecto académico | Orientación Vocacional",
                     text_color=MUTED, font=ctk.CTkFont(size=11)).pack(anchor="w", padx=24, pady=22)
