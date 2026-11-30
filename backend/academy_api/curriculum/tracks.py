"""Track metadata and learning-path mapping for Education 2.0."""

from __future__ import annotations

from typing import Any


def L(en: str, es: str) -> dict[str, str]:
    """Build a bilingual value without repeating the key names everywhere."""
    return {"en": en, "es": es}


BOOTCAMP_TRACKS = [
    {
        "slug": "bootcamp-day-1",
        "position": 100,
        "sort_order": 0,
        "mode": "bootcamp",
        "day": 1,
        "title": L("Day 1 · Variables and logical thinking", "Día 1 · Variables y pensamiento lógico"),
        "description": L(
            "Values, types, operators, pseudocode, flowcharts, and your first C and Python program.",
            "Valores, tipos, operadores, pseudocódigo, diagramas de flujo y tu primer programa en C y Python.",
        ),
    },
    {
        "slug": "bootcamp-day-2",
        "position": 101,
        "sort_order": 1,
        "mode": "bootcamp",
        "day": 2,
        "title": L("Day 2 · Functions, recursion, and flow", "Día 2 · Funciones, recursión y flujo"),
        "description": L(
            "Decompose problems with functions, understand scope, and control decisions and repetition.",
            "Descompón problemas con funciones, comprende el alcance y controla decisiones y repetición.",
        ),
    },
    {
        "slug": "bootcamp-day-3",
        "position": 102,
        "sort_order": 2,
        "mode": "bootcamp",
        "day": 3,
        "title": L("Day 3 · Structures, algorithms, and SQL", "Día 3 · Estructuras, algoritmos y SQL"),
        "description": L(
            "Organize data, compare search and sort strategies, reason about Big O, and ask SQL questions.",
            "Organiza datos, compara búsqueda y ordenamiento, razona sobre Big O y formula preguntas en SQL.",
        ),
    },
    {
        "slug": "bootcamp-day-4",
        "position": 103,
        "sort_order": 3,
        "mode": "bootcamp",
        "day": 4,
        "title": L("Day 4 · Memory and paradigms", "Día 4 · Memoria y paradigmas"),
        "description": L(
            "Pointers and memory, object-oriented design, functional thinking, and asynchronous work.",
            "Punteros y memoria, diseño orientado a objetos, pensamiento funcional y trabajo asíncrono.",
        ),
    },
    {
        "slug": "bootcamp-day-5",
        "position": 104,
        "sort_order": 4,
        "mode": "bootcamp",
        "day": 5,
        "title": L("Day 5 · Databases and integration", "Día 5 · Bases de datos e integración"),
        "description": L(
            "Joins, indexes, transactions, drivers, SDKs, ORMs, and the role of MCP connectors.",
            "Joins, índices, transacciones, drivers, SDKs, ORMs y el papel de los conectores MCP.",
        ),
    },
    {
        "slug": "bootcamp-day-6",
        "position": 105,
        "sort_order": 5,
        "mode": "bootcamp",
        "day": 6,
        "title": L("Day 6 · Web, APIs, and software craft", "Día 6 · Web, APIs y oficio del software"),
        "description": L(
            "HTTP, REST, GraphQL, JSON, webhooks, frontend/backend boundaries, auth, Git, testing, and SOLID.",
            "HTTP, REST, GraphQL, JSON, webhooks, límites frontend/backend, auth, Git, pruebas y SOLID.",
        ),
    },
    {
        "slug": "bootcamp-day-7",
        "position": 106,
        "sort_order": 6,
        "mode": "bootcamp",
        "day": 7,
        "title": L("Day 7 · Linux, AI, cloud, and capstone", "Día 7 · Linux, IA, nube y proyecto final"),
        "description": L(
            "Linux and network security, AI/ML/LLM foundations, DevOps and cloud, then ship a small capstone.",
            "Linux y seguridad de red, fundamentos de IA/ML/LLM, DevOps y nube, y luego un proyecto final pequeño.",
        ),
    },
    {
        "slug": "bootcamp-day-8",
        "position": 107,
        "sort_order": 7,
        "mode": "bootcamp",
        "day": 8,
        "title": L("Day 8 · Logic and debugging mastery", "Día 8 · Dominio de lógica y depuración"),
        "description": L(
            "Truth tables, edge cases, hypotheses, evidence, and a repeatable debugging loop.",
            "Tablas de verdad, casos límite, hipótesis, evidencia y un ciclo de depuración repetible.",
        ),
    },
    {
        "slug": "bootcamp-day-9",
        "position": 108,
        "sort_order": 8,
        "mode": "bootcamp",
        "day": 9,
        "title": L("Day 9 · Algorithm mastery and drills", "Día 9 · Dominio de algoritmos y ejercicios"),
        "description": L(
            "Complexity, search, sort, recursion, and timed algorithm drills with graduated hints.",
            "Complejidad, búsqueda, ordenamiento, recursión y ejercicios cronometrados con pistas graduadas.",
        ),
    },
    {
        "slug": "bootcamp-day-10",
        "position": 109,
        "sort_order": 9,
        "mode": "bootcamp",
        "day": 10,
        "title": L("Day 10 · SQL mastery and mock exam", "Día 10 · Dominio de SQL y examen simulado"),
        "description": L(
            "Joins, GROUP BY, HAVING, subqueries, NULL traps, SQL debugging, and a timed mock exam.",
            "Joins, GROUP BY, HAVING, subconsultas, trampas de NULL, depuración SQL y un examen simulado cronometrado.",
        ),
    },
]

LONG_TERM_TRACKS = [
    {
        "slug": "foundations",
        "position": 110,
        "sort_order": 100,
        "mode": "track",
        "day": None,
        "title": L("Programming foundations", "Fundamentos de programación"),
        "description": L(
            "A durable path through values, logic, functions, control flow, and data structures.",
            "Una ruta duradera por valores, lógica, funciones, flujo de control y estructuras de datos.",
        ),
    },
    {
        "slug": "algorithms",
        "position": 111,
        "sort_order": 101,
        "mode": "track",
        "day": None,
        "title": L("Algorithms and complexity", "Algoritmos y complejidad"),
        "description": L(
            "Search, sort, recursion, and Big O reasoning with small, traceable examples.",
            "Búsqueda, ordenamiento, recursión y razonamiento Big O con ejemplos pequeños y trazables.",
        ),
    },
    {
        "slug": "systems",
        "position": 112,
        "sort_order": 102,
        "mode": "track",
        "day": None,
        "title": L("Systems, memory, and Linux", "Sistemas, memoria y Linux"),
        "description": L(
            "C, pointers, memory safety, processes, networking, and the Linux security baseline.",
            "C, punteros, seguridad de memoria, procesos, redes y la base de seguridad de Linux.",
        ),
    },
    {
        "slug": "data",
        "position": 113,
        "sort_order": 103,
        "mode": "track",
        "day": None,
        "title": L("Data and databases", "Datos y bases de datos"),
        "description": L(
            "SQL, schemas, joins, indexes, transactions, NoSQL choices, connectors, and ORMs.",
            "SQL, esquemas, joins, índices, transacciones, opciones NoSQL, conectores y ORMs.",
        ),
    },
    {
        "slug": "web",
        "position": 114,
        "sort_order": 104,
        "mode": "track",
        "day": None,
        "title": L("Web, APIs, and authentication", "Web, APIs y autenticación"),
        "description": L(
            "HTTP, REST, GraphQL, JSON, webhooks, frontend/backend boundaries, and safe auth.",
            "HTTP, REST, GraphQL, JSON, webhooks, límites frontend/backend y autenticación segura.",
        ),
    },
    {
        "slug": "craft",
        "position": 115,
        "sort_order": 105,
        "mode": "track",
        "day": None,
        "title": L("Software craft", "Oficio del software"),
        "description": L(
            "Git, debugging, automated testing, SOLID design, patterns, and code review habits.",
            "Git, depuración, pruebas automatizadas, diseño SOLID, patrones y hábitos de revisión.",
        ),
    },
    {
        "slug": "ai-cloud",
        "position": 116,
        "sort_order": 106,
        "mode": "track",
        "day": None,
        "title": L("AI, ML, and cloud", "IA, ML y nube"),
        "description": L(
            "How models learn, how LLM applications are bounded, and how software reaches the cloud.",
            "Cómo aprenden los modelos, cómo se limitan las aplicaciones LLM y cómo llega el software a la nube.",
        ),
    },
    {
        "slug": "capstone",
        "position": 117,
        "sort_order": 107,
        "mode": "track",
        "day": None,
        "title": L("Capstone projects", "Proyectos finales"),
        "description": L(
            "Scope, design, build, test, document, and demo a small project without unsafe shortcuts.",
            "Define, diseña, construye, prueba, documenta y demuestra un proyecto pequeño sin atajos inseguros.",
        ),
    },
    {
        "slug": "exam-prep",
        "position": 118,
        "sort_order": 108,
        "mode": "track",
        "day": None,
        "title": L("Exam preparation", "Preparación de examen"),
        "description": L(
            "Logic, algorithms, and SQL mastery with timed drills, mock exams, and weak-topic remediation.",
            "Dominio de lógica, algoritmos y SQL con ejercicios cronometrados, exámenes simulados y refuerzo de temas débiles.",
        ),
    },
]

LAB_TRACKS = [
    {
        "slug": "c",
        "position": 0,
        "sort_order": 200,
        "mode": "lab",
        "day": None,
        "title": L("C language lab", "Laboratorio de C"),
        "description": L("Memory-aware foundations", "Fundamentos conscientes de la memoria"),
    },
    {
        "slug": "cpp",
        "position": 1,
        "sort_order": 201,
        "mode": "lab",
        "day": None,
        "title": L("C++ language lab", "Laboratorio de C++"),
        "description": L("Types, objects, and modern systems", "Tipos, objetos y sistemas modernos"),
    },
    {
        "slug": "python",
        "position": 2,
        "sort_order": 202,
        "mode": "lab",
        "day": None,
        "title": L("Python language lab", "Laboratorio de Python"),
        "description": L("Readable problem solving", "Resolución legible de problemas"),
    },
    {
        "slug": "rust",
        "position": 3,
        "sort_order": 203,
        "mode": "lab",
        "day": None,
        "title": L("Rust language lab", "Laboratorio de Rust"),
        "description": L("Safe systems thinking", "Pensamiento de sistemas seguros"),
    },
    {
        "slug": "javascript",
        "position": 4,
        "sort_order": 204,
        "mode": "lab",
        "day": None,
        "title": L("JavaScript language lab", "Laboratorio de JavaScript"),
        "description": L("Interactive web behavior", "Comportamiento web interactivo"),
    },
    {
        "slug": "typescript",
        "position": 5,
        "sort_order": 205,
        "mode": "lab",
        "day": None,
        "title": L("TypeScript language lab", "Laboratorio de TypeScript"),
        "description": L("Reliable typed interfaces", "Interfaces tipadas y confiables"),
    },
    {
        "slug": "sql",
        "position": 6,
        "sort_order": 206,
        "mode": "lab",
        "day": None,
        "title": L("SQL language lab", "Laboratorio de SQL"),
        "description": L("Questions answered with data", "Preguntas respondidas con datos"),
    },
    {
        "slug": "html-css",
        "position": 7,
        "sort_order": 207,
        "mode": "lab",
        "day": None,
        "title": L("HTML & CSS lab", "Laboratorio de HTML y CSS"),
        "description": L("Accessible web structure", "Estructura web accesible"),
    },
]

TRACKS: list[dict[str, Any]] = BOOTCAMP_TRACKS + LONG_TERM_TRACKS + LAB_TRACKS

# Primary track for each lesson is its bootcamp day. These paths add the
# long-term and language-lab routes that reuse the same lesson and progress.
PATHS: dict[str, list[str]] = {
    "variables-types-operators": ["bootcamp-day-1", "foundations", "python", "javascript"],
    "logical-thinking-pseudocode-flowcharts": ["bootcamp-day-1", "foundations"],
    "first-programs-c-python": ["bootcamp-day-1", "foundations", "c", "python"],
    "day-1-practice-lab": ["bootcamp-day-1", "foundations"],
    "functions-scope": ["bootcamp-day-2", "foundations", "python", "javascript"],
    "recursion": ["bootcamp-day-2", "foundations", "algorithms", "python"],
    "control-flow": ["bootcamp-day-2", "foundations", "c", "python"],
    "structures": ["bootcamp-day-3", "foundations", "c", "cpp"],
    "algorithms-search-sort-big-o": ["bootcamp-day-3", "algorithms", "python"],
    "sql-first-queries": ["bootcamp-day-3", "data", "sql"],
    "pointers-memory": ["bootcamp-day-4", "systems", "c", "cpp"],
    "oop": ["bootcamp-day-4", "systems", "cpp", "python"],
    "functional-async": ["bootcamp-day-4", "foundations", "javascript", "typescript", "python"],
    "databases-joins-indexes-transactions": ["bootcamp-day-5", "data", "sql"],
    "connectors-drivers-sdk-orm-mcp": ["bootcamp-day-5", "data", "python"],
    "rest-graphql-http-json-webhooks": ["bootcamp-day-6", "web", "javascript", "typescript"],
    "frontend-backend-auth": [
        "bootcamp-day-6",
        "web",
        "craft",
        "javascript",
        "typescript",
        "html-css",
    ],
    "git-debugging-testing-solid-patterns": ["bootcamp-day-6", "craft"],
    "linux-networking-security": ["bootcamp-day-7", "systems", "craft"],
    "ai-ml-llms": ["bootcamp-day-7", "ai-cloud", "python"],
    "devops-cloud": ["bootcamp-day-7", "ai-cloud"],
    "capstone-projects": ["bootcamp-day-7", "capstone", "craft"],
    "logic-puzzles-truth-tables": [
        "bootcamp-day-8",
        "foundations",
        "exam-prep",
    ],
    "debugging-mastery": [
        "bootcamp-day-8",
        "craft",
        "exam-prep",
    ],
    "complexity-search-sort-recursion-drills": [
        "bootcamp-day-9",
        "algorithms",
        "exam-prep",
    ],
    "algorithm-mock-drills": [
        "bootcamp-day-9",
        "algorithms",
        "exam-prep",
    ],
    "sql-joins-groupby-having-subqueries": [
        "bootcamp-day-10",
        "data",
        "sql",
        "exam-prep",
    ],
    "sql-debugging-mock-exam": [
        "bootcamp-day-10",
        "data",
        "sql",
        "exam-prep",
    ],
}
