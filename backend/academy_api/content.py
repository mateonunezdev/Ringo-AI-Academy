"""Original Academy curriculum authored for this independent edition.

AI assistance: Codex drafted the bilingual seed content. It does not reproduce
CS50 assessments or solutions and should be reviewed by the project owner before
academic submission.
"""

TRACKS = [
    {
        "slug": "c",
        "title_en": "C",
        "title_es": "C",
        "description_en": "Memory-aware foundations",
        "description_es": "Fundamentos conscientes de la memoria",
    },
    {
        "slug": "cpp",
        "title_en": "C++",
        "title_es": "C++",
        "description_en": "Types, objects, and modern systems",
        "description_es": "Tipos, objetos y sistemas modernos",
    },
    {
        "slug": "python",
        "title_en": "Python",
        "title_es": "Python",
        "description_en": "Readable problem solving",
        "description_es": "Resolución legible de problemas",
    },
    {
        "slug": "rust",
        "title_en": "Rust",
        "title_es": "Rust",
        "description_en": "Safe systems thinking",
        "description_es": "Pensamiento de sistemas seguros",
    },
    {
        "slug": "javascript",
        "title_en": "JavaScript",
        "title_es": "JavaScript",
        "description_en": "Interactive web behavior",
        "description_es": "Comportamiento web interactivo",
    },
    {
        "slug": "typescript",
        "title_en": "TypeScript",
        "title_es": "TypeScript",
        "description_en": "Reliable typed interfaces",
        "description_es": "Interfaces tipadas y confiables",
    },
    {
        "slug": "sql",
        "title_en": "SQL",
        "title_es": "SQL",
        "description_en": "Questions answered with data",
        "description_es": "Preguntas respondidas con datos",
    },
    {
        "slug": "html-css",
        "title_en": "HTML & CSS",
        "title_es": "HTML y CSS",
        "description_en": "Accessible web structure",
        "description_es": "Estructura web accesible",
    },
]


ACTIVITIES = [
    {
        "track_slug": track["slug"],
        "position": index * 2,
        "kind": "lesson",
        "title_en": f"{track['title_en']} first principles",
        "title_es": f"Principios de {track['title_es']}",
        "summary_en": f"Build a mental model before writing {track['title_en']} code.",
        "summary_es": f"Construye un modelo mental antes de escribir código {track['title_es']}.",
        "prompt_en": "Explain the idea in your own words, then mark the lesson complete.",
        "prompt_es": "Explica la idea con tus palabras y luego completa la lección.",
        "options": [],
        "correct_answer": "",
        "explanation_en": "A clear mental model makes later practice easier to debug.",
        "explanation_es": "Un modelo mental claro facilita depurar la práctica posterior.",
    }
    for index, track in enumerate(TRACKS)
] + [
    {
        "track_slug": track["slug"],
        "position": (index * 2) + 1,
        "kind": "quiz",
        "title_en": f"{track['title_en']} checkpoint",
        "title_es": f"Control de {track['title_es']}",
        "summary_en": "Check the purpose of a small program.",
        "summary_es": "Comprueba el propósito de un programa pequeño.",
        "prompt_en": "What should you understand before optimizing a program?",
        "prompt_es": "¿Qué debes comprender antes de optimizar un programa?",
        "options": ["Its correct behavior", "Its file name", "Its editor theme"],
        "correct_answer": "Its correct behavior",
        "explanation_en": "Correctness comes before optimization.",
        "explanation_es": "La corrección precede a la optimización.",
    }
    for index, track in enumerate(TRACKS)
]
