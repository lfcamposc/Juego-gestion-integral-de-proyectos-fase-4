# 🎯 Trivia de Gestión de Proyectos

Un juego interactivo de trivia desarrollado en Python para estudiantes de gestión de proyectos, basado en conceptos fundamentales como EDT, Diagramas de Gantt, Precedencias, Diagramas de Red PERT/CPM y Gestión de Recursos.

## 📋 Características Principales

### 🎮 Modos de Juego
- **Juego Aleatorio**: Mezcla preguntas de todas las categorías
- **Por Categoría**: Enfócate en un tema específico
- **Multijugador**: Hasta 4 jugadores por turnos

### 📚 Categorías Disponibles
- **📊 EDT (Estructura de Desglose de Trabajo)**: 8 preguntas
- **📈 Diagrama de Gantt**: 8 preguntas  
- **🔗 Precedencias/Dependencias**: 8 preguntas
- **🕸️ Diagrama de Red PERT/CPM**: 8 preguntas
- **⚙️ Recursos**: 8 preguntas

**Total: 40+ preguntas educativas**

### 🏆 Sistema de Puntuación
- **Fácil**: 10 puntos
- **Medio**: 20 puntos  
- **Difícil**: 30 puntos
- **Bonus**: +5 puntos por cada 3 respuestas consecutivas correctas
- **Ranking**: Top 5 puntuaciones guardadas localmente

### 🎨 Interfaz Visual
- Colores ANSI para una experiencia atractiva
- Emojis temáticos para cada categoría
- Barras de progreso
- Animaciones simples
- Retroalimentación educativa inmediata

## 🛠️ Requisitos Técnicos

### Versión de Python
- **Python 3.7 o superior**

### Dependencias
**Solo librerías estándar de Python:**
- `random` - Selección aleatoria de preguntas
- `time` - Temporizadores y animaciones
- `json` - Persistencia del ranking
- `os` - Operaciones del sistema
- `sys` - Control de la aplicación

### Compatibilidad
- ✅ Windows 10/11
- ✅ Linux (Ubuntu, Debian, CentOS)
- ✅ macOS
- ✅ Terminales que soporten colores ANSI

## 🚀 Instalación y Ejecución

### Paso 1: Verificar Python
```bash
python --version
# o
python3 --version
```

### Paso 2: Descargar el Juego
Descarga el archivo `trivia_gestion_proyectos.py` a tu directorio de trabajo.

### Paso 3: Ejecutar el Juego
```bash
# En Windows
python trivia_gestion_proyectos.py

# En Linux/Mac
python3 trivia_gestion_proyectos.py
```

## 🎮 Guía de Uso

### Menú Principal
Al iniciar el juego verás las siguientes opciones:

```
🎯 ===== TRIVIA DE GESTIÓN DE PROYECTOS =====
1. 🎲 Juego Aleatorio (Todas las categorías)
2. 📚 Juego por Categoría
3. 👥 Modo Multijugador (2-4 jugadores)
4. 🏆 Ver Ranking
5. ❌ Salir
```

### Ejemplo de Pregunta
```
📊 EDT - Pregunta 1 de 10 [Dificultad: Medio]

¿Cuál es la regla fundamental del EDT que garantiza que se incluya 
todo el trabajo del proyecto?

1) Regla del 80/20
2) Regla del 100%
3) Regla de los 5 porqués
4) Regla del triángulo dorado

Selecciona tu respuesta (1-4): 2

✅ ¡CORRECTO! +20 puntos
💡 Explicación: La regla del 100% establece que el EDT debe incluir 
el 100% del trabajo definido por el alcance del proyecto...
```

### Modo Multijugador
1. Selecciona opción 3 en el menú principal
2. Ingresa el número de jugadores (2-4)
3. Registra los nombres de los jugadores
4. Los jugadores responden por turnos
5. Gana quien tenga más puntos al final

## 📊 Contenido Educativo

### EDT (Estructura de Desglose de Trabajo)
- Regla del 100%
- Niveles jerárquicos
- Paquetes de trabajo
- Diccionario WBS
- Códigos de identificación

### Diagrama de Gantt
- Dependencias (FS, SS, FF, SF)
- Hitos del proyecto
- Línea base
- Duración vs Trabajo
- Recursos asignados

### Precedencias/Dependencias
- Finish-to-Start (FS)
- Start-to-Start (SS)
- Finish-to-Finish (FF)
- Start-to-Finish (SF)
- Adelantos y retrasos

### Diagrama de Red PERT/CPM
- Método AON y AOA
- Early Start/Finish (ES/EF)
- Late Start/Finish (LS/LF)
- Ruta crítica
- Holgura total y libre

### Recursos
- Tipos: Trabajo, Material, Costo
- Calendarios de recursos
- Nivelación de recursos
- Sobreasignación
- Disponibilidad

## 🗂️ Archivos Generados

### ranking.json
Archivo que guarda automáticamente las mejores puntuaciones:
```json
[
    {
        "jugador": "Ana García",
        "puntuacion": 280,
        "fecha": "2024-01-15 14:30:22",
        "preguntas_respondidas": 10,
        "aciertos": 9
    }
]
```

## 🔧 Solución de Problemas

### Error: "No module named 'random'"
**Causa**: Versión de Python muy antigua
**Solución**: Actualiza a Python 3.7+

### Los colores no se muestran
**Causa**: Terminal no compatible con ANSI
**Solución**: 
- Windows: Usa PowerShell o Windows Terminal
- Linux/Mac: Cualquier terminal moderno

### Archivo ranking.json corrupto
**Causa**: Interrupción durante escritura
**Solución**: Elimina el archivo, se recreará automáticamente

### Caracteres extraños en Windows
**Causa**: Codificación de caracteres
**Solución**: 
```bash
# En PowerShell
chcp 65001
python trivia_gestion_proyectos.py
```

## 👨‍🎓 Para Educadores

### Uso en Clase
- **Actividad grupal**: Competencia entre equipos
- **Repaso**: Antes de exámenes
- **Evaluación**: Identificar temas débiles
- **Motivación**: Gamificación del aprendizaje

### Personalización
El código está comentado en español y estructurado para facilitar:
- Agregar nuevas preguntas
- Modificar dificultades
- Cambiar sistema de puntos
- Añadir nuevas categorías

### Integración Curricular
Perfecto para cursos de:
- Gestión de Proyectos
- Administración
- Ingeniería Industrial
- MBA y posgrados afines

## 🤝 Contribución y Mejoras

### Ideas para Expandir
- [ ] Modo examen con tiempo límite
- [ ] Exportar estadísticas a Excel
- [ ] Preguntas con imágenes
- [ ] Modo online multijugador
- [ ] Base de datos de preguntas

### Estructura del Código
```
trivia_gestion_proyectos.py
├── Colors (Códigos ANSI)
├── Question (Clase pregunta)
├── Player (Clase jugador)  
├── RankingSystem (Sistema ranking)
├── QuestionBank (Banco preguntas)
└── TriviaGame (Juego principal)
```

## 📞 Soporte

Para reportar errores o sugerir mejoras:
1. Revisa la sección "Solución de Problemas"
2. Verifica que usas Python 3.7+
3. Documenta el error exacto y pasos para reproducirlo

## 📄 Licencia

Este proyecto es de uso educativo libre. Puedes:
- ✅ Usar en clases y cursos
- ✅ Modificar para tus necesidades
- ✅ Compartir con estudiantes
- ✅ Adaptar contenido educativo

---

**Desarrollado para estudiantes de Gestión de Proyectos**  
*Aprender jugando, crecer profesionalmente* 🚀

## 📈 Ejemplos de Ejecución

### Inicio del Juego
```
🎯 ===== TRIVIA DE GESTIÓN DE PROYECTOS =====

¡Bienvenido al juego de trivia más completo sobre gestión de proyectos!

Características:
📚 40+ preguntas educativas
🎯 5 categorías especializadas  
🏆 Sistema de ranking local
👥 Modo multijugador
💡 Retroalimentación inmediata

¿Listo para poner a prueba tus conocimientos? 🚀
```

### Resultado Final
```
🎉 ¡JUEGO COMPLETADO! 🎉

📊 Estadísticas Finales:
┌─────────────────────────┐
│ Jugador: María López    │
│ Puntuación: 240 puntos  │
│ Aciertos: 8/10 (80%)   │
│ Mejor racha: 4 seguidas │
│ Categoría fuerte: EDT   │
└─────────────────────────┘

🏆 ¡Nueva puntuación en el top 5!
Posición en ranking: #2
```
