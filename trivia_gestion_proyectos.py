#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🎮 TRIVIA GESTIÓN DE PROYECTOS 🎮
Juego educativo interactivo para estudiantes de gestión de proyectos

Temas: EDT, Gantt, Precedencias, Diagrama de Red, Recursos
Autor: Generado para curso UNAD - Gestión Integral de Proyectos I
Versión: 1.0
Python: 3.7+
"""

import random
import time
import json
import os
import sys
from datetime import datetime

# ================================
# CLASES BASE
# ================================

class Colors:
    """Códigos de colores ANSI para terminal"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'

    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'

class Question:
    """Representa una pregunta de trivia"""
    def __init__(self, category, difficulty, question_text, options, correct_answer, explanation):
        self.category = category
        self.difficulty = difficulty
        self.question_text = question_text
        self.options = options
        self.correct_answer = correct_answer
        self.explanation = explanation

    def get_points(self):
        """Puntos según dificultad"""
        points = {"Fácil": 10, "Medio": 20, "Difícil": 30}
        return points.get(self.difficulty, 10)

    def display_question(self, question_number, total_questions):
        """Muestra la pregunta formateada"""
        print(f"\n{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}📊 PREGUNTA {question_number}/{total_questions} - {self.category.upper()} ({self.difficulty}){Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"\n{Colors.WHITE}{Colors.BOLD}{self.question_text}{Colors.RESET}")
        print(f"\n{Colors.YELLOW}Puntos posibles: {self.get_points()}{Colors.RESET}\n")

        letters = ['A', 'B', 'C', 'D']
        for i, option in enumerate(self.options):
            print(f"{Colors.CYAN}{letters[i]}) {Colors.WHITE}{option}{Colors.RESET}")

    def check_answer(self, user_answer):
        """Verifica respuesta"""
        letters = ['A', 'B', 'C', 'D']
        if user_answer.upper() in letters:
            return letters.index(user_answer.upper()) == self.correct_answer
        return False

    def show_explanation(self, is_correct):
        """Muestra retroalimentación"""
        if is_correct:
            print(f"\n{Colors.GREEN}✅ ¡CORRECTO!{Colors.RESET}")
        else:
            letters = ['A', 'B', 'C', 'D']
            correct_letter = letters[self.correct_answer]
            correct_option = self.options[self.correct_answer]
            print(f"\n{Colors.RED}❌ Incorrecto. La respuesta correcta era {correct_letter}) {correct_option}{Colors.RESET}")

        print(f"\n{Colors.YELLOW}💡 Explicación:{Colors.RESET}")
        print(f"{Colors.WHITE}{self.explanation}{Colors.RESET}")

class Player:
    """Representa un jugador"""
    def __init__(self, name):
        self.name = name
        self.score = 0
        self.correct_answers = 0
        self.total_questions = 0
        self.streak = 0
        self.best_streak = 0
        self.lives = 3
        self.category_stats = {
            "EDT": {"correct": 0, "total": 0},
            "Gantt": {"correct": 0, "total": 0},
            "Precedencias": {"correct": 0, "total": 0},
            "Diagrama de Red": {"correct": 0, "total": 0},
            "Recursos": {"correct": 0, "total": 0}
        }

    def answer_question(self, question, is_correct):
        """Procesa respuesta"""
        self.total_questions += 1

        if question.category in self.category_stats:
            self.category_stats[question.category]["total"] += 1
            if is_correct:
                self.category_stats[question.category]["correct"] += 1

        if is_correct:
            self.correct_answers += 1
            self.streak += 1
            self.best_streak = max(self.best_streak, self.streak)

            points = question.get_points()
            streak_bonus = (self.streak // 3) * 5
            total_points = points + streak_bonus
            self.score += total_points

            return total_points, streak_bonus
        else:
            self.streak = 0
            self.lives -= 1
            return 0, 0

    def get_accuracy(self):
        """Calcula precisión"""
        if self.total_questions == 0:
            return 0
        return (self.correct_answers / self.total_questions) * 100

    def get_best_category(self):
        """Mejor categoría del jugador"""
        best_category = None
        best_percentage = 0

        for category, stats in self.category_stats.items():
            if stats["total"] > 0:
                percentage = (stats["correct"] / stats["total"]) * 100
                if percentage > best_percentage:
                    best_percentage = percentage
                    best_category = category

        return best_category, best_percentage

    def display_stats(self):
        """Muestra estadísticas"""
        print(f"\n{Colors.CYAN}📊 ESTADÍSTICAS DE {self.name.upper()}{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*40}{Colors.RESET}")
        print(f"{Colors.YELLOW}Puntuación total: {Colors.WHITE}{self.score} puntos{Colors.RESET}")
        print(f"{Colors.YELLOW}Preguntas respondidas: {Colors.WHITE}{self.total_questions}{Colors.RESET}")
        print(f"{Colors.YELLOW}Respuestas correctas: {Colors.WHITE}{self.correct_answers}{Colors.RESET}")
        print(f"{Colors.YELLOW}Precisión: {Colors.WHITE}{self.get_accuracy():.1f}%{Colors.RESET}")
        print(f"{Colors.YELLOW}Mejor racha: {Colors.WHITE}{self.best_streak} consecutivas{Colors.RESET}")
        print(f"{Colors.YELLOW}Vidas restantes: {Colors.WHITE}{self.lives} ❤️{Colors.RESET}")

        best_cat, best_perc = self.get_best_category()
        if best_cat:
            print(f"{Colors.YELLOW}Mejor categoría: {Colors.WHITE}{best_cat} ({best_perc:.1f}%){Colors.RESET}")

class RankingSystem:
    """Sistema de rankings"""
    def __init__(self, filename="ranking.json"):
        self.filename = filename
        self.rankings = self.load_rankings()

    def load_rankings(self):
        """Carga ranking"""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"Error cargando ranking: {e}")
            return []

    def save_rankings(self):
        """Guarda ranking"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.rankings, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error guardando ranking: {e}")

    def add_score(self, player):
        """Agrega puntuación"""
        score_entry = {
            "name": player.name,
            "score": player.score,
            "accuracy": round(player.get_accuracy(), 1),
            "questions": player.total_questions,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        self.rankings.append(score_entry)
        self.rankings.sort(key=lambda x: x["score"], reverse=True)
        self.rankings = self.rankings[:5]
        self.save_rankings()

    def display_rankings(self):
        """Muestra ranking"""
        print(f"\n{Colors.MAGENTA}🏆 TOP 5 MEJORES PUNTUACIONES{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")

        if not self.rankings:
            print(f"{Colors.YELLOW}No hay puntuaciones registradas aún{Colors.RESET}")
            return

        medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣"]
        for i, entry in enumerate(self.rankings):
            medal = medals[i] if i < len(medals) else f"{i+1}."
            print(f"{medal} {Colors.WHITE}{entry['name']:<15} {Colors.YELLOW}{entry['score']:>4} pts " 
                  f"{Colors.CYAN}({entry['accuracy']:>5.1f}%) {Colors.DIM}{entry['date']}{Colors.RESET}")


# ================================
# BANCO DE PREGUNTAS COMPLETO
# ================================

class QuestionBank:
    """Banco con 40 preguntas organizadas por categorías"""
    def __init__(self):
        self.questions = []
        self._initialize_questions()

    def _initialize_questions(self):
        """Inicializa todas las preguntas del banco"""

        # ================================
        # EDT - 8 PREGUNTAS
        # ================================

        self.questions.extend([
            Question("EDT", "Fácil", "¿Qué significa las siglas EDT en gestión de proyectos?", 
                    ["Estructura de Desarrollo de Tareas", "Estructura de Desglose de Trabajo", "Evaluación de Desarrollo Temporal", "Estrategia de Distribución de Tareas"], 1,
                    "EDT significa Estructura de Desglose de Trabajo (Work Breakdown Structure en inglés). Es una descomposición jerárquica del alcance del proyecto orientada a entregables."),

            Question("EDT", "Fácil", "¿Cuál es el principio fundamental de la regla del 100% en la EDT?",
                    ["Incluir el 100% del presupuesto", "Incluir el 100% del trabajo del proyecto", "Completar el 100% de las tareas", "Usar el 100% de los recursos"], 1,
                    "La regla del 100% establece que la EDT debe incluir el 100% del trabajo definido por el alcance del proyecto, ni más ni menos."),

            Question("EDT", "Medio", "¿Qué caracteriza a un 'paquete de trabajo' en la EDT?",
                    ["Es la unidad más pequeña y gestionable de trabajo", "Es un grupo de proyectos relacionados", "Es el presupuesto total del proyecto", "Es una fase del ciclo de vida"], 0,
                    "Un paquete de trabajo es el nivel más bajo de la EDT, representa trabajo que puede ser asignado a un responsable, tiene criterios de aceptación claros y su duración y coste son estimables."),

            Question("EDT", "Medio", "¿Cuál es la diferencia principal entre una EDT orientada a entregables vs. una orientada a fases?",
                    ["No hay diferencia significativa", "La orientada a entregables se enfoca en 'qué' producir", "La orientada a fases es más moderna", "Solo difieren en el software usado"], 1,
                    "Una EDT orientada a entregables se estructura por 'qué' se va a producir (productos, componentes), mientras que una orientada a fases se estructura por 'cuándo' se hace el trabajo (diseño, construcción, pruebas)."),

            Question("EDT", "Difícil", "¿Cuántos niveles se recomiendan como máximo en una EDT para mantener la manejabilidad?",
                    ["3-4 niveles", "5-6 niveles", "No hay límite", "Siempre exactamente 3"], 1,
                    "Se recomienda no exceder de 5-6 niveles para mantener la EDT manejable. Demasiados niveles crean complejidad innecesaria, muy pocos pueden no proporcionar suficiente detalle."),

            Question("EDT", "Difícil", "¿Qué es el diccionario de la EDT y por qué es importante?",
                    ["Un glosario de términos técnicos", "Un documento que describe cada elemento de la EDT detalladamente", "Una lista de recursos asignados", "El cronograma del proyecto"], 1,
                    "El diccionario de la EDT es un documento que describe cada componente de la EDT, incluyendo alcance del trabajo, entregables, criterios de aceptación, exclusiones y responsabilidades. Es crucial para evitar ambigüedades."),

            Question("EDT", "Medio", "¿Cuál es la regla recomendada 8/80 para los paquetes de trabajo?",
                    ["Entre 8 y 80 días de duración", "Entre 8 y 80 horas de esfuerzo", "Entre 8 y 80 personas asignadas", "Entre 8 y 80% del presupuesto"], 1,
                    "La regla 8/80 sugiere que un paquete de trabajo debería requerir entre 8 y 80 horas de esfuerzo. Menos de 8 horas puede ser demasiado granular, más de 80 horas puede ser difícil de gestionar."),

            Question("EDT", "Difícil", "¿Qué técnica se usa para validar la completitud de la EDT?",
                    ["Revisión por pares", "Trazabilidad con los requisitos del proyecto", "Aprobación del patrocinador", "Comparación con proyectos anteriores"], 1,
                    "La trazabilidad con los requisitos asegura que cada requisito del proyecto esté representado en la EDT y que cada elemento de la EDT tenga un propósito definido en el alcance."),
        ])

        # ================================
        # GANTT - 8 PREGUNTAS
        # ================================

        self.questions.extend([
            Question("Gantt", "Fácil", "¿Qué representa visualmente un diagrama de Gantt?",
                    ["El presupuesto del proyecto", "Las actividades del proyecto en el tiempo", "La estructura organizacional", "Los riesgos del proyecto"], 1,
                    "Un diagrama de Gantt muestra las actividades del proyecto como barras horizontales a lo largo de una línea temporal, permitiendo visualizar duración, fechas de inicio/fin y dependencias."),

            Question("Gantt", "Fácil", "¿Qué es un hito en un cronograma de proyecto?",
                    ["Una actividad de larga duración", "Un punto significativo con duración cero", "Un recurso especializado", "Un tipo de dependencia"], 1,
                    "Un hito es un evento significativo o punto de control en el proyecto que tiene duración cero. Marca puntos importantes como completar una fase, aprobar entregables, etc."),

            Question("Gantt", "Medio", "¿Cuál es la dependencia más común entre actividades?",
                    ["Comienzo-Comienzo (SS)", "Fin-Fin (FF)", "Fin-Comienzo (FS)", "Comienzo-Fin (SF)"], 2,
                    "Fin-Comienzo (FS) es la dependencia más común, donde la actividad sucesora no puede comenzar hasta que termine la predecesora. Por ejemplo: 'Diseñar' debe terminar antes de 'Construir'."),

            Question("Gantt", "Medio", "¿Qué es la línea base del cronograma?",
                    ["El cronograma actual", "La versión aprobada del cronograma original", "El cronograma más optimista", "El cronograma de contingencia"], 1,
                    "La línea base del cronograma es la versión aprobada del cronograma original que se usa como referencia para medir el desempeño y controlar cambios durante la ejecución del proyecto."),

            Question("Gantt", "Difícil", "¿Qué técnica permite acelerar el cronograma superponiendo actividades que normalmente serían secuenciales?",
                    ["Crashing", "Fast-tracking", "Resource leveling", "Critical chain"], 1,
                    "Fast-tracking es realizar actividades en paralelo que normalmente se harían en secuencia, asumiendo cierto riesgo. Crashing es agregar recursos para reducir duración."),

            Question("Gantt", "Difícil", "En la estimación PERT, si el tiempo optimista es 2 días, más probable 5 días y pesimista 14 días, ¿cuál es la estimación esperada?",
                    ["5 días", "6 días", "7 días", "8 días"], 1,
                    "Fórmula PERT: TE = (a + 4m + b) / 6 = (2 + 4×5 + 14) / 6 = (2 + 20 + 14) / 6 = 36 / 6 = 6 días. La estimación PERT pondera más el tiempo más probable."),

            Question("Gantt", "Medio", "¿Qué información NO se puede obtener directamente de un diagrama de Gantt básico?",
                    ["Duración de actividades", "Fechas de inicio y fin", "Dependencias", "Asignación detallada de recursos"], 3,
                    "Un diagrama de Gantt básico muestra actividades, duraciones, fechas y dependencias, pero no muestra detalles de asignación de recursos (quién hace qué y cuándo). Para eso se necesitan vistas adicionales."),

            Question("Gantt", "Medio", "¿Cuál es el propósito principal de usar adelantos (leads) y retrasos (lags) en las dependencias?",
                    ["Acelerar todo el proyecto", "Modelar relaciones más realistas entre actividades", "Reducir costos", "Simplificar el cronograma"], 1,
                    "Los adelantos y retrasos permiten modelar relaciones más complejas y realistas. Por ejemplo, 'pintar puede comenzar 2 días antes de terminar la preparación' (adelanto) o 'esperar 3 días de secado antes de la segunda mano' (retraso).")
        ])


        # ================================
        # PRECEDENCIAS - 8 PREGUNTAS
        # ================================

        self.questions.extend([
            Question("Precedencias", "Fácil", "¿Qué significa la dependencia Fin-Comienzo (FS)?",
                    ["Ambas actividades terminan al mismo tiempo", "La sucesora comienza cuando termina la predecesora", "Ambas actividades comienzan al mismo tiempo", "La predecesora termina cuando comienza la sucesora"], 1,
                    "Fin-Comienzo (FS) significa que la actividad sucesora no puede comenzar hasta que termine completamente la actividad predecesora. Es el tipo de dependencia más común."),

            Question("Precedencias", "Fácil", "¿En qué tipo de dependencia dos actividades deben comenzar al mismo tiempo?",
                    ["FS (Fin-Comienzo)", "SS (Comienzo-Comienzo)", "FF (Fin-Fin)", "SF (Comienzo-Fin)"], 1,
                    "Comienzo-Comienzo (SS) significa que la actividad sucesora no puede comenzar hasta que haya comenzado la predecesora. Útil para actividades que deben sincronizarse al inicio."),

            Question("Precedencias", "Medio", "¿Cuál sería un ejemplo apropiado de dependencia Fin-Fin (FF)?",
                    ["Diseñar → Construir", "Excavar → Cimentar", "Inspección de seguridad → Fin del turno de trabajo", "Planificar → Ejecutar"], 2,
                    "FF (Fin-Fin) significa que la sucesora no puede terminar hasta que termine la predecesora. 'Inspección de seguridad → Fin del turno' es un buen ejemplo: el turno no puede terminar hasta completar la inspección."),

            Question("Precedencias", "Medio", "¿Qué es un adelanto (lead) en una dependencia?",
                    ["Un retraso entre actividades", "Tiempo que se resta de la dependencia", "Una actividad crítica", "Un tipo de recurso"], 1,
                    "Un adelanto (lead) permite que la actividad sucesora comience antes de que termine completamente la predecesora, creando solapamiento. Por ejemplo: FS-2 días significa comenzar 2 días antes del fin de la predecesora."),

            Question("Precedencias", "Medio", "¿En qué situación usarías una dependencia Comienzo-Fin (SF)?",
                    ["Es muy común en construcción", "Casi nunca se usa en la práctica", "Solo en proyectos de software", "Para actividades paralelas"], 1,
                    "SF (Comienzo-Fin) es muy rara en la práctica. Significa que la sucesora no puede terminar hasta que comience la predecesora. Se ve ocasionalmente en sistemas just-in-time o entregas programadas."),

            Question("Precedencias", "Difícil", "Si tienes 'Pintar paredes' con dependencia SS+2 días sobre 'Preparar superficie', ¿qué significa?",
                    ["Pintar comienza 2 días después de comenzar la preparación", "Pintar termina 2 días después de terminar la preparación", "Pintar comienza 2 días antes de comenzar la preparación", "No es una relación válida"], 0,
                    "SS+2 significa Comienzo-Comienzo con retraso de 2 días. 'Pintar paredes' puede comenzar 2 días después de que haya comenzado 'Preparar superficie', permitiendo que la preparación avance antes de comenzar a pintar."),

            Question("Precedencias", "Difícil", "¿Cuál es la diferencia entre dependencias obligatorias y discrecionales?",
                    ["No hay diferencia práctica", "Las obligatorias son por limitaciones físicas, las discrecionales por preferencias", "Las obligatorias son más caras", "Las discrecionales son ilegales"], 1,
                    "Las dependencias obligatorias (duras) son inherentes al trabajo (no puedes pintar antes de tener la pared). Las discrecionales (blandas) son por mejores prácticas o preferencias del equipo."),

            Question("Precedencias", "Difícil", "¿Qué problema puede causar el uso excesivo de dependencias SS y FF?",
                    ["Aumenta los costos", "Complica el análisis de la ruta crítica", "Reduce la calidad", "Acelera demasiado el proyecto"], 1,
                    "El uso excesivo de dependencias SS y FF puede crear cronogramas complejos donde es difícil determinar la ruta crítica y las holguras, complicando el control y la toma de decisiones.")
        ])

        # ================================
        # DIAGRAMA DE RED - 8 PREGUNTAS
        # ================================

        self.questions.extend([
            Question("Diagrama de Red", "Fácil", "¿Qué es la ruta crítica en un diagrama de red?",
                    ["La ruta más corta del proyecto", "La ruta más cara del proyecto", "La ruta más larga que determina la duración mínima", "La ruta con más actividades"], 2,
                    "La ruta crítica es la secuencia más larga de actividades que determina la duración mínima del proyecto. Las actividades en esta ruta no tienen holgura y cualquier retraso afecta la fecha de fin."),

            Question("Diagrama de Red", "Fácil", "¿Qué significa que una actividad tenga holgura total de cero?",
                    ["Es muy fácil de ejecutar", "Está en la ruta crítica", "No tiene recursos asignados", "Ya está completada"], 1,
                    "Una holgura total de cero indica que la actividad está en la ruta crítica. No puede retrasarse sin afectar la fecha de fin del proyecto."),

            Question("Diagrama de Red", "Medio", "¿Cuál es la diferencia entre AON y AOA en diagramas de red?",
                    ["No hay diferencia", "AON pone actividades en nodos, AOA en flechas", "AON es más moderno", "AOA es solo para software"], 1,
                    "AON (Activity On Node) coloca las actividades en los nodos y las dependencias en las flechas. AOA (Activity On Arrow) pone las actividades en las flechas y puede requerir actividades ficticias."),

            Question("Diagrama de Red", "Medio", "¿Qué representan ES, EF, LS y LF en el análisis de ruta crítica?",
                    ["Tipos de recursos", "Cálculos de tiempo para cada actividad", "Fases del proyecto", "Tipos de dependencias"], 1,
                    "ES (Early Start), EF (Early Finish), LS (Late Start), LF (Late Finish) son los cálculos de tiempo que determinan cuándo puede comenzar/terminar cada actividad más temprano y más tarde sin afectar el proyecto."),

            Question("Diagrama de Red", "Medio", "¿Cómo se calcula la holgura total de una actividad?",
                    ["EF - ES", "LF - EF", "LS - ES", "Todas las anteriores"], 2,
                    "La holgura total se calcula como LS - ES (o equivalentemente LF - EF). Representa cuánto se puede retrasar una actividad sin afectar la fecha final del proyecto."),

            Question("Diagrama de Red", "Difícil", "¿Cuál es la diferencia entre holgura total y holgura libre?",
                    ["No hay diferencia", "La libre no afecta otras actividades, la total sí puede", "La total es siempre mayor", "Solo difieren en el cálculo"], 1,
                    "La holgura libre es cuánto se puede retrasar una actividad sin afectar el inicio temprano de actividades sucesoras. La holgura total permite afectar sucesoras mientras no se retrase el proyecto."),

            Question("Diagrama de Red", "Difícil", "En PERT, ¿cómo se calcula la varianza de una actividad?",
                    ["(b - a) / 6", "((b - a) / 6)²", "(b - a)²", "(b + a) / 6"], 1,
                    "La varianza en PERT se calcula como ((b - a) / 6)², donde 'b' es el tiempo pesimista y 'a' el optimista. Esto permite calcular la probabilidad de completar el proyecto en una fecha específica."),

            Question("Diagrama de Red", "Difícil", "¿Qué es el método de cadena crítica (Critical Chain) y cómo difiere de CPM?",
                    ["Son idénticos", "CC considera recursos limitados y agrega buffers", "CC es solo para software", "CC no usa dependencias"], 1,
                    "Critical Chain Method considera las limitaciones de recursos al calcular la ruta crítica y agrega buffers de tiempo para proteger el cronograma, mientras que CPM asume recursos ilimitados.")
        ])

        # ================================
        # RECURSOS - 8 PREGUNTAS
        # ================================

        self.questions.extend([
            Question("Recursos", "Fácil", "¿Cuáles son los tres tipos principales de recursos en gestión de proyectos?",
                    ["Humanos, financieros, tecnológicos", "Trabajo, material, costo", "Internos, externos, mixtos", "Fijos, variables, contingentes"], 1,
                    "Los tres tipos principales son: Trabajo (personas/horas), Material (consumibles como cemento), y Costo (presupuesto, servicios). Cada tipo se gestiona de manera diferente."),

            Question("Recursos", "Fácil", "¿Qué es la sobreasignación de recursos?",
                    ["Asignar recursos muy caros", "Asignar más trabajo del que puede manejar un recurso", "Asignar recursos externos", "Asignar recursos críticos"], 1,
                    "La sobreasignación ocurre cuando se le asigna a un recurso más trabajo del que puede realizar en el tiempo disponible, considerando su calendario y capacidad."),

            Question("Recursos", "Medio", "¿Cuál es la diferencia entre nivelación y suavizado de recursos?",
                    ["Son términos sinónimos", "Nivelación puede cambiar la fecha fin, suavizado no", "Nivelación es más cara", "Suavizado requiere más recursos"], 1,
                    "La nivelación de recursos puede extender la fecha de fin del proyecto para eliminar sobreasignaciones. El suavizado redistribuye el trabajo dentro de las holguras sin cambiar la fecha fin."),

            Question("Recursos", "Medio", "¿Qué es un calendario de recursos?",
                    ["Lista de costos por recurso", "Definición de cuando está disponible cada recurso", "Orden de prioridad de recursos", "Presupuesto por período"], 1,
                    "El calendario de recursos define cuándo cada recurso está disponible (días hábiles, vacaciones, turnos, horas por día), crucial para crear cronogramas realistas."),

            Question("Recursos", "Medio", "¿Cuál es el objetivo típico de utilización de recursos en proyectos?",
                    ["100% siempre", "70-85% en promedio", "50% para flexibilidad", "Depende solo del costo"], 1,
                    "Una utilización de 70-85% es ideal. 100% no deja margen para imprevistos y causa burnout. Menos de 70% puede ser ineficiente económicamente."),

            Question("Recursos", "Medio", "¿Qué es la curva de aprendizaje en la asignación de recursos?",
                    ["El costo de entrenar recursos", "Como mejora la productividad con el tiempo", "La disponibilidad de recursos expertos", "El tiempo de reclutamiento"], 1,
                    "La curva de aprendizaje muestra cómo la productividad de un recurso mejora con el tiempo y la experiencia. Recursos nuevos son inicialmente menos productivos."),

            Question("Recursos", "Difícil", "¿Cómo se calcula la tasa de utilización de un recurso?",
                    ["Horas asignadas / Horas disponibles", "Costo real / Costo presupuestado", "Actividades completadas / Actividades asignadas", "Ninguna es correcta"], 0,
                    "Tasa de utilización = (Horas asignadas a trabajo productivo / Horas disponibles según calendario) × 100%. Es un KPI clave para la eficiencia de recursos."),

            Question("Recursos", "Difícil", "¿Qué técnica se usa para optimizar la asignación cuando hay recursos con habilidades múltiples?",
                    ["Algoritmo de ruta crítica", "Programación lineal o algoritmos de optimización", "Matriz de responsabilidades", "Diagrama de Gantt"], 1,
                    "Para recursos con habilidades múltiples se usan técnicas de investigación operativa como programación lineal, algoritmos genéticos o heurísticas para encontrar la asignación óptima que minimice duración o costo.")
        ])

    def get_questions_by_category(self, category):
        """Retorna preguntas de una categoría específica"""
        return [q for q in self.questions if q.category == category]

    def get_random_questions(self, count=10):
        """Retorna preguntas aleatorias"""
        return random.sample(self.questions, min(count, len(self.questions)))

    def get_questions_by_difficulty(self, difficulty):
        """Retorna preguntas por dificultad"""
        return [q for q in self.questions if q.difficulty == difficulty]

# ================================
# LÓGICA PRINCIPAL DEL JUEGO
# ================================

class TriviaGame:
    """Clase principal que gestiona el juego"""
    def __init__(self):
        self.question_bank = QuestionBank()
        self.ranking_system = RankingSystem()
        self.players = []
        self.current_player_index = 0

    def show_welcome(self):
        """Pantalla de bienvenida"""
        self.clear_screen()
        print(f"{Colors.MAGENTA}{'='*60}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.BLUE}           🎮 TRIVIA GESTIÓN DE PROYECTOS 🎮{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*60}{Colors.RESET}")
        print(f"{Colors.CYAN}        📊 EDT  📈 Gantt  ⚙️ Precedencias  🔗 Red  👥 Recursos{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*60}{Colors.RESET}")
        print(f"\n{Colors.YELLOW}¡Pon a prueba tus conocimientos de gestión de proyectos!{Colors.RESET}")
        print(f"{Colors.WHITE}Creado para estudiantes de UNAD - Gestión Integral de Proyectos I{Colors.RESET}")
        print(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")
        input()

    def clear_screen(self):
        """Limpia la pantalla"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_main_menu(self):
        """Menú principal"""
        while True:
            self.clear_screen()
            print(f"\n{Colors.BOLD}{Colors.BLUE}🎯 MENÚ PRINCIPAL{Colors.RESET}")
            print(f"{Colors.CYAN}{'='*30}{Colors.RESET}")
            print(f"{Colors.WHITE}1. 🎮 Jugar Solo{Colors.RESET}")
            print(f"{Colors.WHITE}2. 👥 Multijugador (2-4 jugadores){Colors.RESET}")
            print(f"{Colors.WHITE}3. 📚 Jugar por Categorías{Colors.RESET}")
            print(f"{Colors.WHITE}4. 🏆 Ver Ranking{Colors.RESET}")
            print(f"{Colors.WHITE}5. ℹ️  Acerca del Juego{Colors.RESET}")
            print(f"{Colors.WHITE}6. 🚪 Salir{Colors.RESET}")

            choice = input(f"\n{Colors.YELLOW}Selecciona una opción (1-6): {Colors.RESET}").strip()

            if choice == '1':
                self.single_player_game()
            elif choice == '2':
                self.multiplayer_game()
            elif choice == '3':
                self.category_game()
            elif choice == '4':
                self.ranking_system.display_rankings()
                input(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")
            elif choice == '5':
                self.show_about()
            elif choice == '6':
                print(f"\n{Colors.GREEN}¡Gracias por jugar! 🎮{Colors.RESET}")
                sys.exit()
            else:
                print(f"{Colors.RED}Opción inválida. Por favor intenta de nuevo.{Colors.RESET}")
                time.sleep(1)

    def single_player_game(self):
        """Juego de un solo jugador"""
        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.BLUE}🎮 MODO INDIVIDUAL{Colors.RESET}")
        name = input(f"{Colors.YELLOW}Ingresa tu nombre: {Colors.RESET}").strip()
        if not name:
            name = "Jugador"

        player = Player(name)
        self.play_game_session(player, 15)  # 15 preguntas

        self.ranking_system.add_score(player)
        player.display_stats()

        if player.score > 0:
            print(f"\n{Colors.GREEN}¡Puntuación guardada en el ranking!{Colors.RESET}")

        input(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")

    def multiplayer_game(self):
        """Juego multijugador"""
        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.BLUE}👥 MODO MULTIJUGADOR{Colors.RESET}")

        # Configurar jugadores
        num_players = self.get_number_input("Número de jugadores (2-4): ", 2, 4)
        players = []

        for i in range(num_players):
            name = input(f"{Colors.YELLOW}Nombre del jugador {i+1}: {Colors.RESET}").strip()
            if not name:
                name = f"Jugador {i+1}"
            players.append(Player(name))

        # Cada jugador responde 10 preguntas
        for player in players:
            print(f"\n{Colors.MAGENTA}🎯 Turno de {player.name}{Colors.RESET}")
            input(f"{Colors.GREEN}Presiona Enter cuando estés listo...{Colors.RESET}")
            self.play_game_session(player, 10)

        # Mostrar resultados finales
        self.show_multiplayer_results(players)
        input(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")

    def category_game(self):
        """Juego por categorías"""
        categories = ["EDT", "Gantt", "Precedencias", "Diagrama de Red", "Recursos"]

        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.BLUE}📚 JUGAR POR CATEGORÍAS{Colors.RESET}")
        print(f"{Colors.CYAN}Selecciona una categoría:{Colors.RESET}")

        for i, category in enumerate(categories, 1):
            print(f"{Colors.WHITE}{i}. {category}{Colors.RESET}")

        choice = self.get_number_input("Categoría (1-5): ", 1, 5)
        selected_category = categories[choice - 1]

        name = input(f"{Colors.YELLOW}Tu nombre: {Colors.RESET}").strip()
        if not name:
            name = "Jugador"

        player = Player(name)
        category_questions = self.question_bank.get_questions_by_category(selected_category)

        if len(category_questions) < 8:
            print(f"{Colors.RED}No hay suficientes preguntas en esta categoría.{Colors.RESET}")
            time.sleep(2)
            return

        # Seleccionar 8 preguntas de la categoría
        selected_questions = random.sample(category_questions, 8)

        print(f"\n{Colors.GREEN}¡Iniciando trivia de {selected_category}!{Colors.RESET}")
        time.sleep(1)

        self.play_questions(player, selected_questions)
        player.display_stats()

        input(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")

    def play_game_session(self, player, num_questions):
        """Sesión de juego principal"""
        questions = self.question_bank.get_random_questions(num_questions)
        self.play_questions(player, questions)

    def play_questions(self, player, questions):
        """Procesa una lista de preguntas"""
        for i, question in enumerate(questions, 1):
            self.clear_screen()

            # Mostrar progreso
            progress = f"Pregunta {i}/{len(questions)}"
            print(f"\n{Colors.MAGENTA}{progress} | Puntuación: {player.score} | Racha: {player.streak} | Vidas: {player.lives} ❤️{Colors.RESET}")

            question.display_question(i, len(questions))

            # Timer opcional (comentado para simplicidad)
            # start_time = time.time()

            while True:
                answer = input(f"\n{Colors.YELLOW}Tu respuesta (A, B, C, D): {Colors.RESET}").strip()
                if answer.upper() in ['A', 'B', 'C', 'D']:
                    break
                print(f"{Colors.RED}Respuesta inválida. Usa A, B, C o D.{Colors.RESET}")

            # Verificar respuesta
            is_correct = question.check_answer(answer)
            points, bonus = player.answer_question(question, is_correct)

            # Mostrar resultado
            question.show_explanation(is_correct)

            if is_correct and bonus > 0:
                print(f"\n{Colors.MAGENTA}🔥 ¡BONUS DE RACHA! +{bonus} puntos extra{Colors.RESET}")

            print(f"\n{Colors.CYAN}Puntuación actual: {player.score} puntos{Colors.RESET}")

            # Verificar si se acabaron las vidas (en modo difícil)
            if player.lives <= 0:
                print(f"\n{Colors.RED}💀 ¡Se acabaron las vidas! Juego terminado.{Colors.RESET}")
                time.sleep(2)
                break

            time.sleep(3)  # Pausa para leer

    def show_multiplayer_results(self, players):
        """Muestra resultados del multijugador"""
        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.MAGENTA}🏆 RESULTADOS FINALES{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")

        # Ordenar por puntuación
        sorted_players = sorted(players, key=lambda p: p.score, reverse=True)
        medals = ["🥇", "🥈", "🥉", "4️⃣"]

        for i, player in enumerate(sorted_players):
            medal = medals[i] if i < len(medals) else f"{i+1}."
            print(f"\n{medal} {Colors.BOLD}{player.name}{Colors.RESET}")
            print(f"   {Colors.YELLOW}Puntuación: {player.score} pts{Colors.RESET}")
            print(f"   {Colors.CYAN}Precisión: {player.get_accuracy():.1f}%{Colors.RESET}")
            print(f"   {Colors.WHITE}Mejor racha: {player.best_streak}{Colors.RESET}")

        # Guardar al ganador en el ranking
        if sorted_players:
            winner = sorted_players[0]
            self.ranking_system.add_score(winner)
            print(f"\n{Colors.GREEN}¡{winner.name} ha sido añadido al ranking!{Colors.RESET}")

    def show_about(self):
        """Información del juego"""
        self.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.BLUE}ℹ️  ACERCA DEL JUEGO{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*40}{Colors.RESET}")
        print(f"{Colors.WHITE}🎮 Trivia Gestión de Proyectos{Colors.RESET}")
        print(f"{Colors.WHITE}📚 Versión: 1.0{Colors.RESET}")
        print(f"{Colors.WHITE}🏫 Para: UNAD - Gestión Integral de Proyectos I{Colors.RESET}")
        print(f"{Colors.WHITE}📝 Código: 102437375{Colors.RESET}")
        print(f"\n{Colors.YELLOW}Características:{Colors.RESET}")
        print(f"{Colors.WHITE}• 40 preguntas en 5 categorías{Colors.RESET}")
        print(f"{Colors.WHITE}• Sistema de puntuación por dificultad{Colors.RESET}")
        print(f"{Colors.WHITE}• Bonus por rachas consecutivas{Colors.RESET}")
        print(f"{Colors.WHITE}• Ranking local persistente{Colors.RESET}")
        print(f"{Colors.WHITE}• Modo individual y multijugador{Colors.RESET}")
        print(f"{Colors.WHITE}• Retroalimentación educativa{Colors.RESET}")
        print(f"\n{Colors.GREEN}¡Diviértete aprendiendo! 🚀{Colors.RESET}")

        input(f"\n{Colors.GREEN}Presiona Enter para continuar...{Colors.RESET}")

    def get_number_input(self, prompt, min_val, max_val):
        """Obtiene input numérico válido"""
        while True:
            try:
                value = int(input(f"{Colors.YELLOW}{prompt}{Colors.RESET}"))
                if min_val <= value <= max_val:
                    return value
                else:
                    print(f"{Colors.RED}Por favor ingresa un número entre {min_val} y {max_val}.{Colors.RESET}")
            except ValueError:
                print(f"{Colors.RED}Por favor ingresa un número válido.{Colors.RESET}")

# ================================
# FUNCIÓN PRINCIPAL
# ================================

def main():
    """Función principal del juego"""
    try:
        game = TriviaGame()
        game.show_welcome()
        game.show_main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Juego interrumpido. ¡Hasta luego! 👋{Colors.RESET}")
    except Exception as e:
        print(f"\n{Colors.RED}Error inesperado: {e}{Colors.RESET}")
        print(f"{Colors.YELLOW}Por favor reporta este error.{Colors.RESET}")

if __name__ == "__main__":
    main()
