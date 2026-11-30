"""Mastery lessons for the ten-day bootcamp (days 8-10)."""

from __future__ import annotations

from .lesson import concept, example, exercise, lesson, notebook, quiz, review_card

LESSONS = [
    lesson(
        slug="logic-puzzles-truth-tables",
        track_slug="bootcamp-day-8",
        day=8,
        position=0,
        minutes=35,
        title_en="Logic puzzles and truth tables",
        title_es="Acertijos lógicos y tablas de verdad",
        summary_en="Reason with propositions, eliminate contradictions, and test every branch.",
        summary_es="Razona con proposiciones, elimina contradicciones y prueba cada rama.",
        objectives_en=[
            "Build a truth table for a compound condition.",
            "Apply AND, OR, NOT, implication, and De Morgan's laws.",
            "Use elimination to solve a small logic puzzle.",
        ],
        objectives_es=[
            "Construir una tabla de verdad para una condición compuesta.",
            "Aplicar AND, OR, NOT, implicación y las leyes de De Morgan.",
            "Usar eliminación para resolver un acertijo lógico pequeño.",
        ],
        explanation_en=(
            "A proposition is a statement that is either true or false. A truth table lists every combination "
            "of inputs and the result of the compound expression. AND is true only when both sides are true; OR "
            "is true when at least one side is true; NOT flips the value. Implication, A implies B, is false only "
            "when A is true and B is false. These rules let you simplify conditions before writing code.\n\n"
            "Logic puzzles add constraints. If Ana is older than Beto and Beto is older than Carla, then Ana is "
            "older than Carla by transitivity. If exactly one statement is true, test each candidate and discard "
            "the ones that create a contradiction. De Morgan's laws are especially useful in code: not (A and B) "
            "is equivalent to (not A) or (not B). Rewrite a confusing condition into a truth table, then simplify "
            "it. This is the same skill you use to find a missing branch in an if statement."
        ),
        explanation_es=(
            "Una proposición es una afirmación que es verdadera o falsa. Una tabla de verdad enumera todas las "
            "combinaciones de entradas y el resultado de la expresión compuesta. AND es verdadero solo cuando "
            "ambos lados son verdaderos; OR es verdadero cuando al menos un lado lo es; NOT invierte el valor. "
            "La implicación, A implica B, es falsa solo cuando A es verdadera y B es falsa. Estas reglas permiten "
            "simplificar condiciones antes de escribir código.\n\n"
            "Los acertijos lógicos añaden restricciones. Si Ana es mayor que Beto y Beto es mayor que Carla, "
            "entonces Ana es mayor que Carla por transitividad. Si exactamente una afirmación es verdadera, prueba "
            "cada candidata y descarta las que crean una contradicción. Las leyes de De Morgan son muy útiles en "
            "código: no (A y B) equivale a (no A) o (no B). Reescribe una condición confusa como tabla de verdad "
            "y simplifícala. Es la misma habilidad para encontrar una rama faltante en un if."
        ),
        concepts=[
            concept(
                "Truth table",
                "Tabla de verdad",
                "A table of every input combination and the resulting truth value.",
                "Una tabla de todas las combinaciones de entrada y el valor de verdad resultante.",
            ),
            concept(
                "Implication",
                "Implicación",
                "A implies B is false only when A is true and B is false.",
                "A implica B es falsa solo cuando A es verdadera y B es falsa.",
            ),
            concept(
                "De Morgan",
                "De Morgan",
                "not (A and B) equals (not A) or (not B); the dual holds for or.",
                "no (A y B) equivale a (no A) o (no B); el dual se cumple para or.",
            ),
            concept(
                "Contradiction",
                "Contradicción",
                "A combination of constraints that cannot all be true at once.",
                "Una combinación de restricciones que no pueden ser verdaderas a la vez.",
            ),
        ],
        examples=[
            example(
                "A truth table",
                "Una tabla de verdad",
                "text",
                "A  B  | A and not B\nT  T  | F\nT  F  | T\nF  T  | F\nF  F  | F",
                "Only the second row is true, so the condition is equivalent to A and not B.",
                "Solo la segunda fila es verdadera, así que la condición equivale a A y no B.",
            ),
            example(
                "De Morgan in code",
                "De Morgan en código",
                "python",
                "if not (is_ready and has_permission):\n    reject()\n# equivalent and often clearer:\nif not is_ready or not has_permission:\n    reject()",
                "Both forms reject the same inputs. The second names the two failure reasons separately.",
                "Ambas formas rechazan las mismas entradas. La segunda nombra por separado las dos razones de fallo.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "List the inputs",
                "Enumera las entradas",
                "Write every input and whether it can be true or false. Pause and count the rows before filling the result.",
                "Escribe cada entrada y si puede ser verdadera o falsa. Pausa y cuenta las filas antes de completar el resultado.",
            ),
            notebook(
                "Negate a condition",
                "Niega una condición",
                "Say 'not (A and B)' aloud, then rewrite it as 'not A or not B'. Continue when both sound equivalent.",
                "Di 'no (A y B)' en voz alta y reescríbelo como 'no A o no B'. Continúa cuando ambos suenen equivalentes.",
            ),
            notebook(
                "Eliminate a contradiction",
                "Elimina una contradicción",
                "If a candidate makes two constraints conflict, discard it and move on. Pause before testing the next candidate.",
                "Si una candidata hace que dos restricciones choquen, descártala y sigue. Pausa antes de probar la siguiente.",
            ),
        ],
        exercises=[
            exercise(
                "Build a truth table for (A or B) and not A. Simplify the result.",
                "Construye una tabla de verdad para (A o B) y no A. Simplifica el resultado.",
                "Evaluate not A first, then combine. Look for rows where the whole expression is true.",
                "Evalúa no A primero y luego combina. Busca filas donde toda la expresión sea verdadera.",
                "The expression is true only when B is true and A is false, so it simplifies to (not A) and B.",
                "La expresión es verdadera solo cuando B es verdadero y A es falso, así que se simplifica a (no A) y B.",
            ),
            exercise(
                "Three friends each make a statement. Exactly one is true. Describe a systematic way to find the truth-teller.",
                "Tres amigos hacen una afirmación cada uno. Exactamente una es verdadera. Describe una forma sistemática de encontrar quién dice la verdad.",
                "Assume each candidate in turn, check all statements, and reject any assumption with zero or two truths.",
                "Supón cada candidata por turno, comprueba todas las afirmaciones y rechaza cualquier suposición con cero o dos verdades.",
                "For each candidate: assume true, evaluate the other two statements, and keep only the assumption that yields exactly one true statement.",
                "Para cada candidata: supón verdadera, evalúa las otras dos afirmaciones y conserva solo la suposición que produce exactamente una afirmación verdadera.",
            ),
        ],
        quiz_data=quiz(
            "When is 'A implies B' false?",
            "¿Cuándo es falsa 'A implica B'?",
            [("When A is true and B is false", "Cuando A es verdadera y B es falsa"), ("When both are true", "Cuando ambas son verdaderas"), ("When both are false", "Cuando ambas son falsas")],
            0,
            "Correct. An implication fails only when the premise is true and the conclusion is false.",
            "Correcto. Una implicación falla solo cuando la premisa es verdadera y la conclusión es falsa.",
            "Not quite. A false premise makes the implication vacuously true.",
            "No exactamente. Una premisa falsa hace la implicación vacuamente verdadera.",
        ),
        mistakes_en=[
            "Treating 'or' as exclusive when the condition is inclusive.",
            "Negating a compound condition by flipping only one side.",
            "Testing one candidate in a puzzle and stopping before checking the constraints.",
        ],
        mistakes_es=[
            "Tratar 'o' como exclusivo cuando la condición es inclusiva.",
            "Negar una condición compuesta invirtiendo solo un lado.",
            "Probar una candidata en un acertijo y parar antes de comprobar las restricciones.",
        ],
        tips_en=[
            "Draw the table before simplifying.",
            "Name each boolean after the fact it represents.",
            "Use De Morgan to turn a negative condition into positive checks.",
        ],
        tips_es=[
            "Dibuja la tabla antes de simplificar.",
            "Nombra cada booleano por el hecho que representa.",
            "Usa De Morgan para convertir una condición negativa en comprobaciones positivas.",
        ],
        review=[
            review_card(
                "When is A and B true?",
                "¿Cuándo es verdadero A y B?",
                "Only when both A and B are true.",
                "Solo cuando A y B son verdaderos.",
            ),
            review_card(
                "State De Morgan's law.",
                "Enuncia la ley de De Morgan.",
                "not (A and B) equals (not A) or (not B).",
                "no (A y B) equivale a (no A) o (no B).",
            ),
        ],
    ),
    lesson(
        slug="debugging-mastery",
        track_slug="bootcamp-day-8",
        day=8,
        position=1,
        minutes=40,
        title_en="Debugging mastery: reproduce, minimize, prove",
        title_es="Dominio de la depuración: reproducir, minimizar, probar",
        summary_en="Find a cause with evidence instead of changing code until the symptom disappears.",
        summary_es="Encuentra una causa con evidencia en lugar de cambiar código hasta que el síntoma desaparezca.",
        objectives_en=[
            "Reproduce a failure with the smallest input.",
            "Form one hypothesis and gather evidence for or against it.",
            "Use bisect, logs, and a regression test to close the loop.",
        ],
        objectives_es=[
            "Reproducir un fallo con la entrada más pequeña.",
            "Formular una hipótesis y reunir evidencia a favor o en contra.",
            "Usar bisección, registros y una prueba de regresión para cerrar el ciclo.",
        ],
        explanation_en=(
            "Debugging is a controlled experiment. First reproduce the failure and write down the expected and "
            "actual behavior. Then minimize the input until the smallest case still fails. A minimal case removes "
            "noise and often reveals the missing condition. Next state one hypothesis: 'the total is wrong because "
            "the discount is applied before tax.' Gather evidence with a log, a trace table, or a focused test. "
            "Change one thing, then re-run the same check.\n\n"
            "If the cause is unclear across many commits, git bisect finds the first bad commit in logarithmic "
            "time. If the bug is in a large function, split it or add a temporary assertion at the boundary. When "
            "the fix is confirmed, write a regression test that fails without the fix and passes with it. Do not "
            "delete the test after the fix. The goal is not only to make the symptom disappear; it is to explain "
            "why it appeared and to prevent the same class of failure."
        ),
        explanation_es=(
            "Depurar es un experimento controlado. Primero reproduce el fallo y escribe el comportamiento esperado "
            "y el real. Luego minimiza la entrada hasta que el caso más pequeño siga fallando. Un caso mínimo quita "
            "ruido y a menudo revela la condición faltante. Después formula una hipótesis: 'el total está mal porque "
            "el descuento se aplica antes del impuesto'. Reúne evidencia con un registro, una tabla de traza o una "
            "prueba enfocada. Cambia una cosa y vuelve a ejecutar la misma comprobación.\n\n"
            "Si la causa no está clara entre muchos commits, git bisect encuentra el primer commit malo en tiempo "
            "logarítmico. Si el error está en una función grande, divídela o añade una aserción temporal en la "
            "frontera. Cuando confirmes la corrección, escribe una prueba de regresión que falle sin el arreglo y "
            "pase con él. No borres la prueba después. El objetivo no es solo hacer desaparecer el síntoma; es "
            "explicar por qué apareció y prevenir la misma clase de fallo."
        ),
        concepts=[
            concept(
                "Minimal reproduction",
                "Reproducción mínima",
                "The smallest input and code path that still shows the failure.",
                "La entrada y el camino de código más pequeños que aún muestran el fallo.",
            ),
            concept(
                "Hypothesis",
                "Hipótesis",
                "A specific, falsifiable explanation for the observed behavior.",
                "Una explicación específica y falsable del comportamiento observado.",
            ),
            concept(
                "Bisect",
                "Bisección",
                "A search that halves a range of commits or inputs to find the first bad one.",
                "Una búsqueda que divide un rango de commits o entradas para encontrar el primero malo.",
            ),
            concept(
                "Regression test",
                "Prueba de regresión",
                "A test that reproduces the bug and prevents it from returning silently.",
                "Una prueba que reproduce el error y evita que vuelva en silencio.",
            ),
        ],
        examples=[
            example(
                "A debugging loop",
                "Un ciclo de depuración",
                "text",
                "1. Reproduce with the smallest input\n2. Record expected and actual\n3. State one hypothesis\n4. Gather evidence\n5. Change one thing\n6. Re-run the same check",
                "If the check still fails, the hypothesis was wrong. Do not stack another guess on top.",
                "Si la comprobación sigue fallando, la hipótesis era falsa. No apiles otra conjetura encima.",
            ),
            example(
                "Git bisect",
                "Bisección con Git",
                "bash",
                "git bisect start\ngit bisect bad HEAD\ngit bisect good v1.2.0\n# test the midpoint, then mark good or bad\n# git bisect reset when finished",
                "Each test halves the remaining commits, so a large history becomes a short sequence of checks.",
                "Cada prueba divide a la mitad los commits restantes, así que un historial grande se vuelve una secuencia corta de comprobaciones.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Write the contract",
                "Escribe el contrato",
                "Say what should happen and what actually happens, with exact values. Pause and remove any vague word such as 'broken'.",
                "Di qué debería ocurrir y qué ocurre realmente, con valores exactos. Pausa y elimina palabras vagas como 'roto'.",
            ),
            notebook(
                "Shrink the input",
                "Reduce la entrada",
                "Delete one field or one item at a time while the failure remains. Continue when the case is as small as possible.",
                "Elimina un campo o un elemento a la vez mientras el fallo permanezca. Continúa cuando el caso sea lo más pequeño posible.",
            ),
            notebook(
                "Protect the fix",
                "Protege la corrección",
                "Write the regression test before or immediately after the fix. Pause and name the behavior it protects.",
                "Escribe la prueba de regresión antes o inmediatamente después del arreglo. Pausa y nombra el comportamiento que protege.",
            ),
        ],
        exercises=[
            exercise(
                "A total is wrong only when the cart is empty. Write the minimal reproduction and one hypothesis.",
                "Un total está mal solo cuando el carrito está vacío. Escribe la reproducción mínima y una hipótesis.",
                "Use total([]) and compare with the expected 0. Consider a division by the number of items.",
                "Usa total([]) y compara con el 0 esperado. Considera una división por el número de elementos.",
                "Minimal case: total([]) returns NaN. Hypothesis: the function divides by len(items) without an empty check.",
                "Caso mínimo: total([]) devuelve NaN. Hipótesis: la función divide por len(items) sin comprobar el vacío.",
            ),
            exercise(
                "A bug appeared sometime in the last 200 commits. Describe how bisect reduces the search.",
                "Un error apareció en algún momento de los últimos 200 commits. Describe cómo la bisección reduce la búsqueda.",
                "Each good/bad test removes half of the remaining range.",
                "Cada prueba bueno/malo elimina la mitad del rango restante.",
                "About eight tests are enough for 200 commits because 2^8 is 256; each test halves the range.",
                "Unas ocho pruebas bastan para 200 commits porque 2^8 es 256; cada prueba divide el rango a la mitad.",
            ),
        ],
        quiz_data=quiz(
            "What is the first step in a controlled debugging loop?",
            "¿Cuál es el primer paso en un ciclo de depuración controlado?",
            [("Reproduce the failure and record expected versus actual", "Reproducir el fallo y registrar esperado frente a real"), ("Rewrite the function", "Reescribir la función"), ("Add random logs", "Añadir registros al azar")],
            0,
            "Correct. A reproduced, observed failure is the evidence that anchors every later step.",
            "Correcto. Un fallo reproducido y observado es la evidencia que ancla cada paso posterior.",
            "Not quite. Rewriting before diagnosis destroys evidence.",
            "No exactamente. Reescribir antes de diagnosticar destruye la evidencia.",
        ),
        mistakes_en=[
            "Changing several lines at once and losing track of the cause.",
            "Closing a bug without a regression test.",
            "Treating a passing test as proof that the underlying explanation is correct.",
        ],
        mistakes_es=[
            "Cambiar varias líneas a la vez y perder la causa.",
            "Cerrar un error sin una prueba de regresión.",
            "Tratar una prueba que pasa como prueba de que la explicación subyacente es correcta.",
        ],
        tips_en=[
            "Keep a debugging log with hypothesis, evidence, and result.",
            "Minimize before theorizing.",
            "Re-run the exact same check after every change.",
        ],
        tips_es=[
            "Mantén un registro con hipótesis, evidencia y resultado.",
            "Minimiza antes de teorizar.",
            "Vuelve a ejecutar exactamente la misma comprobación tras cada cambio.",
        ],
        review=[
            review_card(
                "What makes a good reproduction?",
                "¿Qué hace buena a una reproducción?",
                "It is small, deterministic, and shows the failure with exact values.",
                "Es pequeña, determinista y muestra el fallo con valores exactos.",
            ),
            review_card(
                "Why write a regression test?",
                "¿Por qué escribir una prueba de regresión?",
                "It proves the fix and prevents the same bug from returning silently.",
                "Prueba la corrección y evita que el mismo error vuelva en silencio.",
            ),
        ],
    ),
    lesson(
        slug="complexity-search-sort-recursion-drills",
        track_slug="bootcamp-day-9",
        day=9,
        position=0,
        minutes=45,
        title_en="Complexity, search, sort, and recursion drills",
        title_es="Ejercicios de complejidad, búsqueda, ordenamiento y recursión",
        summary_en="Count work, trace recursion, and choose the right algorithm under time pressure.",
        summary_es="Cuenta el trabajo, traza la recursión y elige el algoritmo correcto bajo presión de tiempo.",
        objectives_en=[
            "Derive Big O from loops, halving, and recursion.",
            "Trace binary search, merge sort, and a recursive call stack.",
            "Choose an algorithm from its preconditions and constraints.",
        ],
        objectives_es=[
            "Deducir Big O a partir de bucles, divisiones a la mitad y recursión.",
            "Trazar búsqueda binaria, merge sort y una pila de llamadas recursiva.",
            "Elegir un algoritmo a partir de sus precondiciones y restricciones.",
        ],
        explanation_en=(
            "Complexity is a counting exercise. A loop over n items is O(n). Two nested loops over n are O(n^2). "
            "Halving the problem each step is O(log n). A recursion that splits into two halves and does O(n) work "
            "to combine them is O(n log n). Constants and smaller terms are dropped because the growth rate is what "
            "matters at scale. Always state the input that n measures and the operation you are counting.\n\n"
            "Search and sort are trade-offs. Linear search needs no precondition and is O(n). Binary search is "
            "O(log n) but requires sorted data. Merge sort is stable and O(n log n) but uses extra memory; quicksort "
            "is often fast in practice but has an O(n^2) worst case. Recursion needs a base case and progress toward "
            "it; each call consumes a stack frame. Under exam pressure, read the constraint first: sorted or not, "
            "memory limit, duplicates, and the required output. The constraint usually points to the algorithm."
        ),
        explanation_es=(
            "La complejidad es un ejercicio de conteo. Un bucle sobre n elementos es O(n). Dos bucles anidados sobre "
            "n son O(n^2). Dividir el problema a la mitad en cada paso es O(log n). Una recursión que se divide en "
            "dos mitades y hace O(n) trabajo para combinarlas es O(n log n). Las constantes y términos menores se "
            "descartan porque la tasa de crecimiento es lo que importa a escala. Declara siempre qué mide n y qué "
            "operación cuentas.\n\n"
            "Búsqueda y ordenamiento son compromisos. La búsqueda lineal no necesita precondición y es O(n). La "
            "binaria es O(log n) pero requiere datos ordenados. Merge sort es estable y O(n log n) pero usa memoria "
            "extra; quicksort suele ser rápido en la práctica pero tiene un peor caso O(n^2). La recursión necesita "
            "un caso base y progreso hacia él; cada llamada consume un marco de pila. Bajo presión de examen, lee "
            "primero la restricción: ordenado o no, límite de memoria, duplicados y salida requerida. La restricción "
            "suele señalar el algoritmo."
        ),
        concepts=[
            concept(
                "Growth rate",
                "Tasa de crecimiento",
                "How work grows as the input size grows, ignoring constants.",
                "Cómo crece el trabajo al crecer la entrada, ignorando constantes.",
            ),
            concept(
                "Precondition",
                "Precondición",
                "A condition the input must satisfy for an algorithm to be correct.",
                "Una condición que la entrada debe cumplir para que el algoritmo sea correcto.",
            ),
            concept(
                "Stability",
                "Estabilidad",
                "A sort is stable when equal keys keep their original relative order.",
                "Un ordenamiento es estable cuando claves iguales conservan su orden relativo original.",
            ),
            concept(
                "Recursion depth",
                "Profundidad de recursión",
                "The maximum number of active frames; deep recursion can overflow the stack.",
                "El número máximo de marcos activos; la recursión profunda puede desbordar la pila.",
            ),
        ],
        examples=[
            example(
                "Binary search trace",
                "Traza de búsqueda binaria",
                "text",
                "items = [1, 3, 5, 7, 9, 11], target = 7\nlow=0 high=5 mid=2 (5) -> low=3\nlow=3 high=5 mid=4 (9) -> high=3\nlow=3 high=3 mid=3 (7) -> found",
                "Each comparison removes half the remaining range, so the number of steps is logarithmic.",
                "Cada comparación elimina la mitad del rango restante, así que el número de pasos es logarítmico.",
            ),
            example(
                "Merge sort split",
                "División de merge sort",
                "text",
                "[8, 3, 5, 1]\n-> [8, 3] [5, 1]\n-> [8] [3] [5] [1]\n-> [3, 8] [1, 5]\n-> [1, 3, 5, 8]",
                "There are log n levels of splitting and O(n) merging per level, giving O(n log n).",
                "Hay log n niveles de división y O(n) de mezcla por nivel, dando O(n log n).",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Count the operations",
                "Cuenta las operaciones",
                "Say what n measures and which operation you are counting. Pause and write the count for the smallest loop.",
                "Di qué mide n y qué operación cuentas. Pausa y escribe el conteo del bucle más pequeño.",
            ),
            notebook(
                "State the precondition",
                "Declara la precondición",
                "Before choosing binary search, say 'the data is sorted'. Continue only when the precondition is true.",
                "Antes de elegir búsqueda binaria, di 'los datos están ordenados'. Continúa solo cuando la precondición sea verdadera.",
            ),
            notebook(
                "Draw the recursion",
                "Dibuja la recursión",
                "Draw the first three calls and the first return. Pause and check that each call moves toward the base.",
                "Dibuja las tres primeras llamadas y el primer retorno. Pausa y comprueba que cada llamada avanza hacia la base.",
            ),
        ],
        exercises=[
            exercise(
                "A sorted list has 1,048,576 items. About how many comparisons does binary search need in the worst case?",
                "Una lista ordenada tiene 1,048,576 elementos. ¿Cuántas comparaciones necesita aproximadamente la búsqueda binaria en el peor caso?",
                "Count how many times you can halve the list before reaching one; 2^20 is about one million.",
                "Cuenta cuántas veces puedes dividir la lista a la mitad antes de llegar a uno; 2^20 es cerca de un millón.",
                "About 20 comparisons, because log2(1,048,576) = 20.",
                "Unas 20 comparaciones, porque log2(1,048,576) = 20.",
            ),
            exercise(
                "A recursive function splits a list into two halves and merges in linear time. Write its recurrence and complexity.",
                "Una función recursiva divide una lista en dos mitades y mezcla en tiempo lineal. Escribe su recurrencia y complejidad.",
                "The recurrence is T(n) = 2T(n/2) + O(n).",
                "La recurrencia es T(n) = 2T(n/2) + O(n).",
                "T(n) = 2T(n/2) + O(n) solves to O(n log n).",
                "T(n) = 2T(n/2) + O(n) se resuelve como O(n log n).",
            ),
        ],
        quiz_data=quiz(
            "Why is binary search O(log n)?",
            "¿Por qué la búsqueda binaria es O(log n)?",
            [("Each step halves the remaining search space", "Cada paso divide a la mitad el espacio de búsqueda restante"), ("It checks every item once", "Revisa cada elemento una vez"), ("It uses recursion", "Usa recursión")],
            0,
            "Correct. Halving is the source of the logarithmic growth.",
            "Correcto. Dividir a la mitad es el origen del crecimiento logarítmico.",
            "Not quite. Checking every item is linear search; recursion alone does not imply log n.",
            "No exactamente. Revisar cada elemento es búsqueda lineal; la recursión por sí sola no implica log n.",
        ),
        mistakes_en=[
            "Using binary search without sorting first.",
            "Confusing O(n log n) with O(log n).",
            "Forgetting that recursion consumes stack frames.",
        ],
        mistakes_es=[
            "Usar búsqueda binaria sin ordenar primero.",
            "Confundir O(n log n) con O(log n).",
            "Olvidar que la recursión consume marcos de pila.",
        ],
        tips_en=[
            "Write n and the counted operation before the answer.",
            "Check the precondition before the algorithm.",
            "Trace the first three recursive calls, not only the result.",
        ],
        tips_es=[
            "Escribe n y la operación contada antes de la respuesta.",
            "Comprueba la precondición antes del algoritmo.",
            "Traza las tres primeras llamadas recursivas, no solo el resultado.",
        ],
        review=[
            review_card(
                "What does O(n log n) usually come from?",
                "¿De dónde suele venir O(n log n)?",
                "Log n levels of splitting with O(n) work per level.",
                "Log n niveles de división con O(n) trabajo por nivel.",
            ),
            review_card(
                "What does binary search require?",
                "¿Qué requiere la búsqueda binaria?",
                "Sorted data and a direct way to compare the target with the middle.",
                "Datos ordenados y una forma directa de comparar el objetivo con el medio.",
            ),
        ],
    ),
    lesson(
        slug="algorithm-mock-drills",
        track_slug="bootcamp-day-9",
        day=9,
        position=1,
        minutes=30,
        title_en="Timed algorithm drill strategy",
        title_es="Estrategia para ejercicios cronometrados de algoritmos",
        summary_en="Spend the first minute reading constraints, then choose, trace, and verify.",
        summary_es="Dedica el primer minuto a leer restricciones, luego elige, traza y verifica.",
        objectives_en=[
            "Read constraints before choosing an algorithm.",
            "Eliminate options with a counterexample.",
            "Allocate time across reading, solving, and checking.",
        ],
        objectives_es=[
            "Leer restricciones antes de elegir un algoritmo.",
            "Eliminar opciones con un contraejemplo.",
            "Distribuir el tiempo entre lectura, resolución y comprobación.",
        ],
        explanation_en=(
            "A timed drill rewards a repeatable routine more than raw speed. Spend the first minute underlining "
            "the input size, whether the data is sorted, the memory limit, duplicates, and the exact output. These "
            "constraints eliminate algorithms before you write anything. If n is small, a simple O(n^2) solution may "
            "be acceptable. If n is a million and the data is sorted, binary search is a strong candidate. If the "
            "answer must preserve the original order of equal keys, choose a stable sort.\n\n"
            "When the question is multiple choice, try to falsify options instead of proving one from scratch. A "
            "single counterexample is enough to eliminate an option. When the question asks for complexity, count "
            "the dominant operation and drop constants. When it asks for a trace, write the state after each step. "
            "Reserve the last minute to check the base case, the precondition, and the units of the answer. If you "
            "are stuck, write the brute-force solution and then improve the part that repeats work."
        ),
        explanation_es=(
            "Un ejercicio cronometrado premia una rutina repetible más que la velocidad pura. Dedica el primer "
            "minuto a subrayar el tamaño de la entrada, si los datos están ordenados, el límite de memoria, los "
            "duplicados y la salida exacta. Estas restricciones eliminan algoritmos antes de escribir nada. Si n es "
            "pequeño, una solución simple O(n^2) puede ser aceptable. Si n es un millón y los datos están "
            "ordenados, la búsqueda binaria es una buena candidata. Si la respuesta debe conservar el orden original "
            "de claves iguales, elige un ordenamiento estable.\n\n"
            "En una pregunta de opción múltiple, intenta falsar opciones en lugar de demostrar una desde cero. Un "
            "solo contraejemplo basta para eliminar una opción. Si preguntan por complejidad, cuenta la operación "
            "dominante y descarta constantes. Si piden una traza, escribe el estado tras cada paso. Reserva el "
            "último minuto para comprobar el caso base, la precondición y las unidades de la respuesta. Si te "
            "atascas, escribe la solución de fuerza bruta y mejora la parte que repite trabajo."
        ),
        concepts=[
            concept(
                "Constraint-first reading",
                "Lectura de restricciones primero",
                "Extract size, order, memory, duplicates, and output before choosing a method.",
                "Extrae tamaño, orden, memoria, duplicados y salida antes de elegir un método.",
            ),
            concept(
                "Counterexample",
                "Contraejemplo",
                "One concrete input that proves an option or hypothesis false.",
                "Una entrada concreta que demuestra que una opción o hipótesis es falsa.",
            ),
            concept(
                "Brute force first",
                "Fuerza bruta primero",
                "A correct baseline that you can optimize only after it works.",
                "Una base correcta que puedes optimizar solo después de que funcione.",
            ),
            concept(
                "Time budget",
                "Presupuesto de tiempo",
                "A deliberate split between reading, solving, and checking.",
                "Una división deliberada entre leer, resolver y comprobar.",
            ),
        ],
        examples=[
            example(
                "A three-minute drill",
                "Un ejercicio de tres minutos",
                "text",
                "0:00-0:30 read constraints\n0:30-2:00 choose and trace\n2:00-2:40 verify edge cases\n2:40-3:00 write the answer and units",
                "The routine prevents spending all the time on the first idea.",
                "La rutina evita gastar todo el tiempo en la primera idea.",
            ),
            example(
                "Eliminate an option",
                "Elimina una opción",
                "text",
                "Claim: binary search works on any list.\nCounterexample: [3, 1, 2], target 3.\nThe first middle comparison can discard the target. Eliminate the claim.",
                "A counterexample is faster and safer than a long proof under time pressure.",
                "Un contraejemplo es más rápido y seguro que una demostración larga bajo presión.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Underline the constraints",
                "Subraya las restricciones",
                "Circle n, sorted or unsorted, memory, duplicates, and the output. Pause and say which algorithm each constraint rules out.",
                "Marca n, ordenado o no, memoria, duplicados y la salida. Pausa y di qué algoritmo descarta cada restricción.",
            ),
            notebook(
                "Write a counterexample",
                "Escribe un contraejemplo",
                "For each wrong-looking option, try the smallest input that could break it. Continue when one fails.",
                "Para cada opción que parezca incorrecta, prueba la entrada más pequeña que podría romperla. Continúa cuando una falle.",
            ),
            notebook(
                "Check the units",
                "Comprueba las unidades",
                "A complexity answer is not a runtime in seconds. Pause and check whether the question asks for growth, count, or output.",
                "Una respuesta de complejidad no es un tiempo en segundos. Pausa y comprueba si la pregunta pide crecimiento, conteo o salida.",
            ),
        ],
        exercises=[
            exercise(
                "A drill says n = 1,000,000, data is sorted, and memory is tight. Which search do you choose and why?",
                "Un ejercicio dice n = 1,000,000, los datos están ordenados y la memoria es escasa. ¿Qué búsqueda eliges y por qué?",
                "Sorted data enables binary search; it uses O(1) extra memory in the iterative form.",
                "Los datos ordenados permiten búsqueda binaria; usa O(1) memoria extra en forma iterativa.",
                "Iterative binary search: O(log n) time and O(1) extra memory.",
                "Búsqueda binaria iterativa: O(log n) tiempo y O(1) memoria extra.",
            ),
            exercise(
                "An option claims merge sort is O(n) because merging is linear. Give a one-sentence correction.",
                "Una opción afirma que merge sort es O(n) porque la mezcla es lineal. Da una corrección en una frase.",
                "Merging is linear per level, but there are log n levels.",
                "La mezcla es lineal por nivel, pero hay log n niveles.",
                "Merge sort is O(n log n) because O(n) merging happens at each of O(log n) levels.",
                "Merge sort es O(n log n) porque la mezcla O(n) ocurre en cada uno de los O(log n) niveles.",
            ),
        ],
        quiz_data=quiz(
            "What should you extract first from a timed algorithm question?",
            "¿Qué debes extraer primero de una pregunta cronometrada de algoritmos?",
            [("Input size, order, limits, and required output", "Tamaño de entrada, orden, límites y salida requerida"), ("The name of the author", "El nombre del autor"), ("The color of the button", "El color del botón")],
            0,
            "Correct. Constraints narrow the algorithm before any code is written.",
            "Correcto. Las restricciones estrechan el algoritmo antes de escribir código.",
            "Not quite. Presentation details do not determine the algorithm.",
            "No exactamente. Los detalles de presentación no determinan el algoritmo.",
        ),
        mistakes_en=[
            "Choosing an algorithm before reading the constraints.",
            "Proving one option instead of eliminating the others.",
            "Forgetting to check the base case and precondition.",
        ],
        mistakes_es=[
            "Elegir un algoritmo antes de leer las restricciones.",
            "Demostrar una opción en lugar de eliminar las demás.",
            "Olvidar comprobar el caso base y la precondición.",
        ],
        tips_en=[
            "Keep a one-page complexity cheat sheet.",
            "Practice with a visible timer and review your pacing.",
            "Write the brute-force idea first, then improve it.",
        ],
        tips_es=[
            "Mantén una hoja de referencia de complejidades.",
            "Practica con un temporizador visible y revisa tu ritmo.",
            "Escribe primero la idea de fuerza bruta y luego mejórala.",
        ],
        review=[
            review_card(
                "Why read constraints first?",
                "¿Por qué leer las restricciones primero?",
                "They eliminate algorithms and reveal the intended complexity.",
                "Eliminan algoritmos y revelan la complejidad esperada.",
            ),
            review_card(
                "When is a counterexample useful?",
                "¿Cuándo es útil un contraejemplo?",
                "To eliminate a false claim quickly with one concrete input.",
                "Para eliminar rápidamente una afirmación falsa con una entrada concreta.",
            ),
        ],
    ),
    lesson(
        slug="sql-joins-groupby-having-subqueries",
        track_slug="bootcamp-day-10",
        day=10,
        position=0,
        minutes=45,
        title_en="SQL joins, GROUP BY, HAVING, and subqueries",
        title_es="SQL: joins, GROUP BY, HAVING y subconsultas",
        summary_en="Combine tables, aggregate groups, filter after aggregation, and nest a question inside a question.",
        summary_es="Combina tablas, agrega grupos, filtra después de agregar y anida una pregunta dentro de otra.",
        objectives_en=[
            "Choose inner, left, or cross joins from the required rows.",
            "Group rows and filter groups with HAVING.",
            "Use a subquery or a grouped join to answer a multi-step question.",
        ],
        objectives_es=[
            "Elegir inner, left o cross join según las filas requeridas.",
            "Agrupar filas y filtrar grupos con HAVING.",
            "Usar una subconsulta o un join agrupado para responder una pregunta de varios pasos.",
        ],
        explanation_en=(
            "A join combines rows from two tables using a matching condition. INNER JOIN keeps only matching "
            "pairs. LEFT JOIN keeps every row from the left table and fills missing right-side columns with NULL. "
            "A CROSS JOIN pairs every row with every row and is rarely what you want by accident. Before writing "
            "the join, say which rows must survive even when there is no match.\n\n"
            "GROUP BY collapses rows into groups, one row per key. Aggregates such as COUNT, SUM, AVG, MIN, and MAX "
            "then compute per group. WHERE filters rows before grouping; HAVING filters groups after aggregation. "
            "A subquery answers an inner question first, and the outer query uses its result. For example, find "
            "customers whose order count is above average by grouping orders, then comparing with a subquery that "
            "computes the average count. Always check whether a join multiplies rows before you aggregate; a "
            "many-to-many join can inflate COUNT and SUM."
        ),
        explanation_es=(
            "Un join combina filas de dos tablas mediante una condición de coincidencia. INNER JOIN conserva solo "
            "los pares que coinciden. LEFT JOIN conserva todas las filas de la tabla izquierda y rellena con NULL "
            "las columnas derechas ausentes. CROSS JOIN empareja cada fila con cada fila y rara vez es lo que "
            "quieres por accidente. Antes de escribir el join, di qué filas deben sobrevivir aunque no haya "
            "coincidencia.\n\n"
            "GROUP BY colapsa filas en grupos, una fila por clave. Las agregaciones COUNT, SUM, AVG, MIN y MAX "
            "calculan por grupo. WHERE filtra filas antes de agrupar; HAVING filtra grupos después de agregar. "
            "Una subconsulta responde primero una pregunta interna y la consulta externa usa su resultado. Por "
            "ejemplo, encuentra clientes cuyo número de pedidos supera el promedio agrupando pedidos y comparando "
            "con una subconsulta que calcula el promedio. Comprueba siempre si un join multiplica filas antes de "
            "agregar; un join muchos-a-muchos puede inflar COUNT y SUM."
        ),
        concepts=[
            concept(
                "LEFT JOIN",
                "LEFT JOIN",
                "Keeps every left row, including those with no match on the right.",
                "Conserva cada fila izquierda, incluidas las que no tienen coincidencia a la derecha.",
            ),
            concept(
                "GROUP BY",
                "GROUP BY",
                "Collapses rows with the same key into one group for aggregation.",
                "Colapsa filas con la misma clave en un grupo para agregar.",
            ),
            concept(
                "HAVING",
                "HAVING",
                "Filters groups after aggregation, unlike WHERE which filters rows before.",
                "Filtra grupos después de agregar, a diferencia de WHERE que filtra filas antes.",
            ),
            concept(
                "Subquery",
                "Subconsulta",
                "A query nested inside another query to answer an intermediate question.",
                "Una consulta anidada dentro de otra para responder una pregunta intermedia.",
            ),
        ],
        examples=[
            example(
                "Customers with no orders",
                "Clientes sin pedidos",
                "sql",
                "SELECT c.id, c.name\nFROM customers AS c\nLEFT JOIN orders AS o ON o.customer_id = c.id\nWHERE o.id IS NULL;",
                "The LEFT JOIN preserves customers; the NULL test keeps only those with no matching order.",
                "El LEFT JOIN conserva clientes; la prueba NULL deja solo los que no tienen pedido.",
            ),
            example(
                "Groups above a threshold",
                "Grupos por encima de un umbral",
                "sql",
                "SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nHAVING COUNT(*) > 3\nORDER BY order_count DESC;",
                "WHERE cannot filter COUNT(*) because aggregation happens after WHERE. HAVING is the correct tool.",
                "WHERE no puede filtrar COUNT(*) porque la agregación ocurre después. HAVING es la herramienta correcta.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the rows that survive",
                "Nombra las filas que sobreviven",
                "Before choosing a join, say which table must keep unmatched rows. Pause and pick INNER or LEFT.",
                "Antes de elegir un join, di qué tabla debe conservar filas sin coincidencia. Pausa y elige INNER o LEFT.",
            ),
            notebook(
                "Separate WHERE and HAVING",
                "Separa WHERE y HAVING",
                "Row condition before grouping uses WHERE; group condition after aggregation uses HAVING. Continue when each condition is in the right clause.",
                "La condición de fila antes de agrupar usa WHERE; la de grupo después de agregar usa HAVING. Continúa cuando cada condición esté en la cláusula correcta.",
            ),
            notebook(
                "Check for row multiplication",
                "Comprueba la multiplicación de filas",
                "A join can turn one order into several rows. Pause and ask whether COUNT should count orders or joined rows.",
                "Un join puede convertir un pedido en varias filas. Pausa y pregunta si COUNT debe contar pedidos o filas unidas.",
            ),
        ],
        exercises=[
            exercise(
                "Write a query for customers whose total order amount is above 500, including customers with no orders as zero.",
                "Escribe una consulta para clientes cuyo monto total de pedidos supera 500, incluyendo clientes sin pedidos como cero.",
                "Use LEFT JOIN, COALESCE(SUM(...), 0), GROUP BY, and HAVING.",
                "Usa LEFT JOIN, COALESCE(SUM(...), 0), GROUP BY y HAVING.",
                "SELECT c.id, c.name, COALESCE(SUM(o.total), 0) AS total FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name HAVING COALESCE(SUM(o.total), 0) > 500;",
                "SELECT c.id, c.name, COALESCE(SUM(o.total), 0) AS total FROM customers c LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id, c.name HAVING COALESCE(SUM(o.total), 0) > 500;",
            ),
            exercise(
                "Explain why adding a second join to order_items can make COUNT(*) too large.",
                "Explica por qué añadir un segundo join a order_items puede hacer que COUNT(*) sea demasiado grande.",
                "Each order row can match several item rows, so the same order repeats.",
                "Cada fila de pedido puede coincidir con varias filas de artículo, así que el mismo pedido se repite.",
                "COUNT(*) counts joined rows, not distinct orders. Use COUNT(DISTINCT o.id) or aggregate items in a subquery.",
                "COUNT(*) cuenta filas unidas, no pedidos distintos. Usa COUNT(DISTINCT o.id) o agrega artículos en una subconsulta.",
            ),
        ],
        quiz_data=quiz(
            "Which clause filters groups after COUNT?",
            "¿Qué cláusula filtra grupos después de COUNT?",
            [("HAVING", "HAVING"), ("WHERE", "WHERE"), ("LIMIT", "LIMIT")],
            0,
            "Correct. HAVING runs after grouping and aggregation.",
            "Correcto. HAVING se ejecuta después de agrupar y agregar.",
            "Not quite. WHERE filters rows before grouping, and LIMIT only caps the result.",
            "No exactamente. WHERE filtra filas antes de agrupar y LIMIT solo limita el resultado.",
        ),
        mistakes_en=[
            "Using WHERE to filter an aggregate such as COUNT(*) > 3.",
            "Using INNER JOIN when unmatched left rows must be kept.",
            "Aggregating after a join that duplicated the base rows.",
        ],
        mistakes_es=[
            "Usar WHERE para filtrar una agregación como COUNT(*) > 3.",
            "Usar INNER JOIN cuando deben conservarse filas izquierdas sin coincidencia.",
            "Agregar después de un join que duplicó las filas base.",
        ],
        tips_en=[
            "Say the surviving rows before writing the join.",
            "Check COUNT(*) versus COUNT(DISTINCT id).",
            "Test with a customer who has zero orders.",
        ],
        tips_es=[
            "Di las filas que sobreviven antes de escribir el join.",
            "Comprueba COUNT(*) frente a COUNT(DISTINCT id).",
            "Prueba con un cliente que tiene cero pedidos.",
        ],
        review=[
            review_card(
                "WHERE versus HAVING?",
                "¿WHERE frente a HAVING?",
                "WHERE filters rows before grouping; HAVING filters groups after aggregation.",
                "WHERE filtra filas antes de agrupar; HAVING filtra grupos después de agregar.",
            ),
            review_card(
                "When does LEFT JOIN keep a row?",
                "¿Cuándo conserva una fila LEFT JOIN?",
                "Always for the left table, even when there is no match on the right.",
                "Siempre para la tabla izquierda, aunque no haya coincidencia a la derecha.",
            ),
        ],
    ),
    lesson(
        slug="sql-debugging-mock-exam",
        track_slug="bootcamp-day-10",
        day=10,
        position=1,
        minutes=40,
        title_en="SQL debugging and mock-exam strategy",
        title_es="Depuración SQL y estrategia de examen simulado",
        summary_en="Find NULL traps, duplicate joins, and wrong groupings before the timer ends.",
        summary_es="Encuentra trampas de NULL, joins duplicados y agrupaciones incorrectas antes de que termine el tiempo.",
        objectives_en=[
            "Debug a query by checking rows, groups, and joins separately.",
            "Recognize NULL, duplicate, and HAVING mistakes.",
            "Use a timed mock exam and review weak topics.",
        ],
        objectives_es=[
            "Depurar una consulta revisando filas, grupos y joins por separado.",
            "Reconocer errores de NULL, duplicados y HAVING.",
            "Usar un examen simulado cronometrado y revisar los temas débiles.",
        ],
        explanation_en=(
            "SQL bugs often come from a wrong mental model of the intermediate result. Run the query in pieces: "
            "first SELECT * with the join, then add WHERE, then GROUP BY, then HAVING. At each step, inspect the row "
            "count and a few sample rows. A LEFT JOIN that becomes an INNER JOIN because of a WHERE condition on the "
            "right table is a classic mistake. NULL comparisons are another: WHERE right.id = 5 removes unmatched "
            "rows, while WHERE right.id IS NULL keeps them.\n\n"
            "Duplicate rows usually mean a one-to-many join was aggregated without DISTINCT. A HAVING error usually "
            "means an aggregate was placed in WHERE. A grouping error usually means a non-aggregated column is "
            "selected without being in GROUP BY. Use EXPLAIN to see the plan and check indexes for slow joins. For "
            "the mock exam, read the required output first, write the query in stages, and test the empty and "
            "duplicate cases. After submitting, review every wrong answer and open the recommended lesson; the "
            "score is useful only if it changes what you study next."
        ),
        explanation_es=(
            "Los errores de SQL suelen venir de un modelo mental equivocado del resultado intermedio. Ejecuta la "
            "consulta por partes: primero SELECT * con el join, luego añade WHERE, después GROUP BY y finalmente "
            "HAVING. En cada paso, revisa el número de filas y algunas muestras. Un LEFT JOIN que se convierte en "
            "INNER JOIN por una condición WHERE sobre la tabla derecha es un error clásico. Las comparaciones NULL "
            "son otro: WHERE right.id = 5 elimina filas sin coincidencia, mientras que WHERE right.id IS NULL las "
            "conserva.\n\n"
            "Las filas duplicadas suelen significar que se agregó un join uno-a-muchos sin DISTINCT. Un error de "
            "HAVING suele significar que una agregación se puso en WHERE. Un error de agrupación suele significar "
            "que se selecciona una columna no agregada sin estar en GROUP BY. Usa EXPLAIN para ver el plan y revisa "
            "índices en joins lentos. Para el examen simulado, lee primero la salida requerida, escribe la consulta "
            "por etapas y prueba los casos vacío y duplicado. Tras enviar, revisa cada respuesta incorrecta y abre "
            "la lección recomendada; la puntuación solo sirve si cambia lo que estudias después."
        ),
        concepts=[
            concept(
                "Intermediate result",
                "Resultado intermedio",
                "The rows produced after each clause; inspect it to locate the bug.",
                "Las filas producidas tras cada cláusula; inspecciónalas para localizar el error.",
            ),
            concept(
                "NULL trap",
                "Trampa de NULL",
                "A comparison with NULL is unknown, and a WHERE on the right table can remove LEFT JOIN rows.",
                "Una comparación con NULL es desconocida, y un WHERE sobre la tabla derecha puede eliminar filas de LEFT JOIN.",
            ),
            concept(
                "Row multiplication",
                "Multiplicación de filas",
                "A one-to-many join repeats base rows and inflates aggregates.",
                "Un join uno-a-muchos repite filas base e infla las agregaciones.",
            ),
            concept(
                "Query plan",
                "Plan de consulta",
                "The database's execution strategy; EXPLAIN reveals scans, joins, and index use.",
                "La estrategia de ejecución de la base; EXPLAIN revela escaneos, joins y uso de índices.",
            ),
        ],
        examples=[
            example(
                "A LEFT JOIN trap",
                "Una trampa de LEFT JOIN",
                "sql",
                "-- keeps customers with no orders\nSELECT c.id\nFROM customers c LEFT JOIN orders o ON o.customer_id = c.id\nWHERE o.id IS NULL;\n\n-- accidentally removes them\nSELECT c.id\nFROM customers c LEFT JOIN orders o ON o.customer_id = c.id\nWHERE o.total > 100;",
                "The second query's WHERE condition rejects NULL right-side rows, effectively making it an inner join.",
                "La condición WHERE de la segunda consulta rechaza las filas derechas NULL, convirtiéndola de hecho en un inner join.",
            ),
            example(
                "Debug in stages",
                "Depura por etapas",
                "text",
                "1. join only -> check row count\n2. add WHERE -> check rows removed\n3. add GROUP BY -> check one row per key\n4. add HAVING -> check groups removed\n5. add ORDER BY/LIMIT -> check final output",
                "If the row count changes unexpectedly at a stage, the bug is in that stage.",
                "Si el número de filas cambia inesperadamente en una etapa, el error está en esa etapa.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Inspect the join first",
                "Inspecciona el join primero",
                "Run the join alone and compare the row count with the base table. Pause and explain any increase.",
                "Ejecuta el join solo y compara el número de filas con la tabla base. Pausa y explica cualquier aumento.",
            ),
            notebook(
                "Protect unmatched rows",
                "Protege las filas sin coincidencia",
                "A WHERE on the right table can silently turn a LEFT JOIN into an inner join. Continue when you can name the safe condition.",
                "Un WHERE sobre la tabla derecha puede convertir silenciosamente un LEFT JOIN en inner join. Continúa cuando puedas nombrar la condición segura.",
            ),
            notebook(
                "Review the score",
                "Revisa la puntuación",
                "A mock exam is a map of what to study next. Pause and choose one weak topic for tomorrow.",
                "Un examen simulado es un mapa de qué estudiar después. Pausa y elige un tema débil para mañana.",
            ),
        ],
        exercises=[
            exercise(
                "A LEFT JOIN query returns only customers with orders. Identify the likely cause and a fix.",
                "Una consulta con LEFT JOIN devuelve solo clientes con pedidos. Identifica la causa probable y una solución.",
                "Look for a WHERE condition on a right-table column.",
                "Busca una condición WHERE sobre una columna de la tabla derecha.",
                "The WHERE on orders filters out NULL rows. Move the condition into the ON clause or allow NULL explicitly.",
                "El WHERE sobre orders elimina las filas NULL. Mueve la condición a ON o permite NULL explícitamente.",
            ),
            exercise(
                "A COUNT is twice as large as expected after adding order_items. State two fixes.",
                "Un COUNT es el doble de lo esperado tras añadir order_items. Indica dos soluciones.",
                "The join repeats order rows. Count distinct orders or aggregate items separately.",
                "El join repite filas de pedido. Cuenta pedidos distintos o agrega artículos por separado.",
                "Use COUNT(DISTINCT o.id), or aggregate order_items in a subquery and join the aggregated result.",
                "Usa COUNT(DISTINCT o.id), o agrega order_items en una subconsulta y une el resultado agregado.",
            ),
        ],
        quiz_data=quiz(
            "Why can a WHERE condition on the right table break a LEFT JOIN?",
            "¿Por qué una condición WHERE sobre la tabla derecha puede romper un LEFT JOIN?",
            [("It rejects rows where the right side is NULL", "Rechaza filas donde el lado derecho es NULL"), ("It sorts the result", "Ordena el resultado"), ("It changes the table name", "Cambia el nombre de la tabla")],
            0,
            "Correct. The NULL right-side rows fail the condition, so unmatched left rows disappear.",
            "Correcto. Las filas derechas NULL fallan la condición, así que las filas izquierdas sin coincidencia desaparecen.",
            "Not quite. Sorting is ORDER BY; the issue is row filtering.",
            "No exactamente. El orden es ORDER BY; el problema es el filtrado de filas.",
        ),
        mistakes_en=[
            "Putting an aggregate condition in WHERE instead of HAVING.",
            "Counting joined rows when distinct base rows were intended.",
            "Assuming a query is fast without checking its plan or indexes.",
        ],
        mistakes_es=[
            "Poner una condición de agregación en WHERE en lugar de HAVING.",
            "Contar filas unidas cuando se pretendían filas base distintas.",
            "Suponer que una consulta es rápida sin revisar su plan o índices.",
        ],
        tips_en=[
            "Build the query in stages and inspect each intermediate result.",
            "Test with empty, duplicate, and unmatched data.",
            "After a mock exam, schedule the weakest topic first.",
        ],
        tips_es=[
            "Construye la consulta por etapas e inspecciona cada resultado intermedio.",
            "Prueba con datos vacíos, duplicados y sin coincidencia.",
            "Tras un examen simulado, programa primero el tema más débil.",
        ],
        review=[
            review_card(
                "How do you debug a complex query?",
                "¿Cómo depuras una consulta compleja?",
                "Run it in stages and inspect row counts and samples after each clause.",
                "Ejecútala por etapas e inspecciona conteos y muestras tras cada cláusula.",
            ),
            review_card(
                "What does a mock exam score tell you?",
                "¿Qué te dice la puntuación de un examen simulado?",
                "Which topics to study next, not just a final grade.",
                "Qué temas estudiar después, no solo una nota final.",
            ),
        ],
    ),
]
