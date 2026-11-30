"""Bootcamp lessons for days 2 through 4."""

from __future__ import annotations

from .lesson import concept, example, exercise, lesson, notebook, quiz, review_card

LESSONS = [
    lesson(
        slug="functions-scope",
        track_slug="bootcamp-day-2",
        day=2,
        position=0,
        minutes=35,
        title_en="Functions and scope",
        title_es="Funciones y alcance",
        summary_en="Name a transformation, give it inputs, return a result, and keep its internals private.",
        summary_es="Nombra una transformación, dale entradas, devuelve un resultado y mantén su interior privado.",
        objectives_en=[
            "Write a function with parameters and a return value.",
            "Explain local scope and why globals create coupling.",
            "Separate a pure calculation from input and output.",
        ],
        objectives_es=[
            "Escribir una función con parámetros y valor de retorno.",
            "Explicar el alcance local y por qué las globales crean acoplamiento.",
            "Separar un cálculo puro de la entrada y la salida.",
        ],
        explanation_en=(
            "A function is a named transformation. Parameters are its inputs, the body is the work, and the "
            "return value is the result. A good function has one job and a name that describes that job. If you "
            "need the word 'and' to describe it, it probably wants to be two functions. Functions let you test "
            "a small piece directly instead of running the whole program.\n\n"
            "Scope is the region where a name exists. A local variable is created inside the function and "
            "disappears when it returns. A global variable lives for the whole program, so any function can "
            "change it; that makes behavior hard to predict. Prefer passing values in and returning values out. "
            "A pure function depends only on its arguments and has no side effects, which makes it easy to test. "
            "Keep input, calculation, and output as separate steps."
        ),
        explanation_es=(
            "Una función es una transformación con nombre. Los parámetros son sus entradas, el cuerpo es el "
            "trabajo y el valor de retorno es el resultado. Una buena función tiene una sola tarea y un nombre "
            "que la describe. Si necesitas la palabra 'y' para describirla, probablemente sean dos funciones. "
            "Las funciones permiten probar una pieza pequeña directamente en lugar de ejecutar todo el programa.\n\n"
            "El alcance es la región donde existe un nombre. Una variable local se crea dentro de la función y "
            "desaparece al retornar. Una variable global vive durante todo el programa, así que cualquier función "
            "puede cambiarla; eso hace difícil predecir el comportamiento. Prefiere pasar valores y devolver "
            "valores. Una función pura depende solo de sus argumentos y no tiene efectos secundarios, lo que "
            "facilita las pruebas. Mantén entrada, cálculo y salida como pasos separados."
        ),
        concepts=[
            concept(
                "Parameter",
                "Parámetro",
                "A named input declared by the function; the caller supplies an argument.",
                "Una entrada con nombre declarada por la función; quien llama proporciona un argumento.",
            ),
            concept(
                "Return value",
                "Valor de retorno",
                "The result handed back to the caller; None or void means no useful value.",
                "El resultado devuelto a quien llama; None o void significa que no hay valor útil.",
            ),
            concept(
                "Local scope",
                "Alcance local",
                "Names created inside a function are invisible outside it.",
                "Los nombres creados dentro de una función son invisibles fuera de ella.",
            ),
            concept(
                "Pure function",
                "Función pura",
                "Same inputs always produce the same output, with no hidden state changes.",
                "Las mismas entradas siempre producen la misma salida, sin cambios de estado ocultos.",
            ),
        ],
        examples=[
            example(
                "A testable average",
                "Un promedio comprobable",
                "python",
                "def average(scores):\n    if not scores:\n        return None\n    return sum(scores) / len(scores)\n\nprint(average([80, 90, 100]))  # 90.0\nprint(average([]))              # None",
                "The calculation is separate from printing. You can test the empty case without a user interface.",
                "El cálculo está separado de la impresión. Puedes probar el caso vacío sin interfaz de usuario.",
            ),
            example(
                "Scope in C",
                "Alcance en C",
                "c",
                "#include <stdio.h>\n\nint square(int value)\n{\n    int result = value * value;\n    return result;\n}\n\nint main(void)\n{\n    printf(\"%d\\n\", square(5));\n    return 0;\n}",
                "result exists only inside square. Trying to print it in main would be a compile error.",
                "result solo existe dentro de square. Intentar imprimirlo en main sería un error de compilación.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "One job",
                "Una tarea",
                "Say the function name and its single job. If the name needs 'and', split the function. Pause and rewrite one vague name.",
                "Di el nombre de la función y su única tarea. Si el nombre necesita 'y', divide la función. Pausa y reescribe un nombre vago.",
            ),
            notebook(
                "Follow the value",
                "Sigue el valor",
                "Trace an argument into the parameter, through the body, and back as a return value. Continue when you can point to each step.",
                "Sigue un argumento hasta el parámetro, a través del cuerpo y de vuelta como valor de retorno. Continúa cuando puedas señalar cada paso.",
            ),
            notebook(
                "Protect the boundary",
                "Protege el límite",
                "A function should not silently depend on a global that another function might change. Pause and list the inputs it really needs.",
                "Una función no debería depender en silencio de una global que otra función podría cambiar. Pausa y enumera las entradas que realmente necesita.",
            ),
        ],
        exercises=[
            exercise(
                "Write a function is_even(number) that returns True or False. Then write one test for 0, one for 2, and one for 3.",
                "Escribe una función is_even(number) que devuelva True o False. Luego escribe una prueba para 0, una para 2 y una para 3.",
                "Use the remainder operator: a number is even when number % 2 == 0.",
                "Usa el operador de resto: un número es par cuando number % 2 == 0.",
                "def is_even(number): return number % 2 == 0. Expected: True, True, False.",
                "def is_even(number): return number % 2 == 0. Esperado: True, True, False.",
            ),
            exercise(
                "Refactor a program that reads a price, applies tax, and prints the result into three functions: read_price, add_tax, and show_total.",
                "Refactoriza un programa que lee un precio, aplica impuesto e imprime el resultado en tres funciones: read_price, add_tax y show_total.",
                "Keep the calculation pure. Only read_price and show_total touch input and output.",
                "Mantén el cálculo puro. Solo read_price y show_total tocan entrada y salida.",
                "read_price returns a number; add_tax(price, rate) returns price * (1 + rate); show_total prints it.",
                "read_price devuelve un número; add_tax(price, rate) devuelve price * (1 + rate); show_total lo imprime.",
            ),
        ],
        quiz_data=quiz(
            "What happens to a local variable when its function returns?",
            "¿Qué ocurre con una variable local cuando su función retorna?",
            [
                ("It goes out of scope and is no longer accessible", "Sale de alcance y ya no es accesible"),
                ("It becomes global automatically", "Se vuelve global automáticamente"),
                ("It is printed automatically", "Se imprime automáticamente"),
            ],
            0,
            "Correct. The name belongs to the function's scope and disappears when the call ends.",
            "Correcto. El nombre pertenece al alcance de la función y desaparece cuando termina la llamada.",
            "Not quite. Locals do not become global; passing a value out requires a return.",
            "No exactamente. Las locales no se vuelven globales; para sacar un valor hace falta un return.",
        ),
        mistakes_en=[
            "Printing inside a calculation function, which makes it harder to reuse.",
            "Forgetting to return a value and then using None as if it were a number.",
            "Using a global counter when a parameter and return value would be clearer.",
        ],
        mistakes_es=[
            "Imprimir dentro de una función de cálculo, lo que dificulta reutilizarla.",
            "Olvidar devolver un valor y luego usar None como si fuera un número.",
            "Usar un contador global cuando un parámetro y un retorno serían más claros.",
        ],
        tips_en=[
            "Write the function signature before the body.",
            "Test the smallest input and the empty input first.",
            "Name functions with verbs: calculate_total, not total.",
        ],
        tips_es=[
            "Escribe la firma de la función antes del cuerpo.",
            "Prueba primero la entrada más pequeña y la vacía.",
            "Nombra las funciones con verbos: calcular_total, no total.",
        ],
        review=[
            review_card(
                "What makes a function pure?",
                "¿Qué hace pura a una función?",
                "It depends only on its arguments and has no side effects.",
                "Depende solo de sus argumentos y no tiene efectos secundarios.",
            ),
            review_card(
                "Why avoid globals?",
                "¿Por qué evitar las globales?",
                "Any function can change them, so behavior becomes hard to trace and test.",
                "Cualquier función puede cambiarlas, así que el comportamiento se vuelve difícil de rastrear y probar.",
            ),
        ],
    ),
    lesson(
        slug="recursion",
        track_slug="bootcamp-day-2",
        day=2,
        position=1,
        minutes=35,
        title_en="Recursion and the call stack",
        title_es="Recursión y la pila de llamadas",
        summary_en="Solve a problem by solving a smaller version of itself, with a base case that stops.",
        summary_es="Resuelve un problema resolviendo una versión más pequeña, con un caso base que detiene.",
        objectives_en=[
            "Identify a base case and a recursive case.",
            "Trace a recursive call and the stack it creates.",
            "Recognize when recursion is less appropriate than a loop.",
        ],
        objectives_es=[
            "Identificar un caso base y un caso recursivo.",
            "Trazar una llamada recursiva y la pila que crea.",
            "Reconocer cuándo la recursión es menos apropiada que un bucle.",
        ],
        explanation_en=(
            "Recursion is a function that calls itself on a smaller input. Two parts are mandatory: a base case "
            "that returns without calling again, and a recursive case that makes progress toward the base. "
            "Without the base case, the calls continue until the stack runs out. Without progress, the same "
            "problem repeats forever.\n\n"
            "Each call gets its own frame on the call stack. When the base case returns, the frames unwind in "
            "reverse order. That is why a recursive factorial multiplies from the smallest value back up. "
            "Recursion is a natural fit for trees, nested data, and divide-and-conquer algorithms. A simple "
            "countdown or accumulation is often clearer as a loop, and deep recursion can overflow the stack. "
            "Choose the form that makes the stopping rule obvious."
        ),
        explanation_es=(
            "La recursión es una función que se llama a sí misma con una entrada más pequeña. Dos partes son "
            "obligatorias: un caso base que retorna sin volver a llamar, y un caso recursivo que avanza hacia la "
            "base. Sin el caso base, las llamadas continúan hasta agotar la pila. Sin progreso, el mismo problema "
            "se repite para siempre.\n\n"
            "Cada llamada tiene su propio marco en la pila de llamadas. Cuando el caso base retorna, los marcos se "
            "desenrollan en orden inverso. Por eso un factorial recursivo multiplica desde el valor más pequeño "
            "hacia arriba. La recursión encaja en árboles, datos anidados y algoritmos de divide y vencerás. Una "
            "cuenta regresiva o una acumulación simple suelen ser más claras como bucle, y la recursión profunda "
            "puede desbordar la pila. Elige la forma que haga obvia la regla de parada."
        ),
        concepts=[
            concept(
                "Base case",
                "Caso base",
                "The smallest input that can be answered directly, stopping the recursion.",
                "La entrada más pequeña que se puede responder directamente y detiene la recursión.",
            ),
            concept(
                "Recursive case",
                "Caso recursivo",
                "A call on a smaller input that moves toward the base case.",
                "Una llamada con una entrada más pequeña que avanza hacia el caso base.",
            ),
            concept(
                "Call stack",
                "Pila de llamadas",
                "The stack of active function frames; each recursive call adds a frame.",
                "La pila de marcos de funciones activas; cada llamada recursiva añade un marco.",
            ),
            concept(
                "Stack overflow",
                "Desbordamiento de pila",
                "The failure that occurs when too many frames are active at once.",
                "El fallo que ocurre cuando hay demasiados marcos activos a la vez.",
            ),
        ],
        examples=[
            example(
                "Factorial",
                "Factorial",
                "python",
                "def factorial(n):\n    if n <= 1:          # base case\n        return 1\n    return n * factorial(n - 1)\n\nprint(factorial(4))  # 24",
                "The call factorial(4) waits for factorial(3), which waits for factorial(2), then unwinds with 2, 6, 24.",
                "La llamada factorial(4) espera a factorial(3), que espera a factorial(2), y luego se desenrolla con 2, 6, 24.",
            ),
            example(
                "A recursive directory walk",
                "Un recorrido recursivo de carpetas",
                "text",
                "visit(folder):\n  for entry in folder:\n    if entry is a file: show(entry)\n    else: visit(entry)   # smaller tree",
                "A folder tree is naturally recursive. The base case is an empty folder or a file.",
                "Un árbol de carpetas es naturalmente recursivo. El caso base es una carpeta vacía o un archivo.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the stop",
                "Nombra la parada",
                "Say the base case first, in one sentence. If you cannot, the recursion is not designed yet. Pause and write it down.",
                "Di el caso base primero, en una frase. Si no puedes, la recursión aún no está diseñada. Pausa y escríbelo.",
            ),
            notebook(
                "Prove progress",
                "Demuestra el progreso",
                "Each recursive call must move closer to the base. Trace n, n-1, n-2 and show the direction. Continue when the movement is undeniable.",
                "Cada llamada recursiva debe acercarse a la base. Traza n, n-1, n-2 y muestra la dirección. Continúa cuando el movimiento sea indiscutible.",
            ),
            notebook(
                "Unwind the stack",
                "Desenrolla la pila",
                "Draw the calls as a stack, then cross them off as they return. Pause before comparing the result with a loop version.",
                "Dibuja las llamadas como una pila y táchalas al retornar. Pausa antes de comparar el resultado con una versión en bucle.",
            ),
        ],
        exercises=[
            exercise(
                "Write a recursive function count_down(n) that prints n, n-1, ..., 0. Identify the base case and the progress step.",
                "Escribe una función recursiva count_down(n) que imprima n, n-1, ..., 0. Identifica el caso base y el paso de progreso.",
                "The base case is n < 0. The recursive call uses n - 1.",
                "El caso base es n < 0. La llamada recursiva usa n - 1.",
                "if n < 0: return; print(n); count_down(n - 1).",
                "if n < 0: return; print(n); count_down(n - 1).",
            ),
            exercise(
                "Explain why factorial(1000) may fail in Python even though the logic is correct.",
                "Explica por qué factorial(1000) puede fallar en Python aunque la lógica sea correcta.",
                "Think about how many frames are active at the deepest point.",
                "Piensa cuántos marcos están activos en el punto más profundo.",
                "Python has a recursion limit; the call stack can overflow. An iterative version avoids that limit.",
                "Python tiene un límite de recursión; la pila puede desbordarse. Una versión iterativa evita ese límite.",
            ),
        ],
        quiz_data=quiz(
            "What is the purpose of a base case?",
            "¿Cuál es el propósito de un caso base?",
            [
                ("To stop the recursion with a direct answer", "Detener la recursión con una respuesta directa"),
                ("To make the program run faster", "Hacer que el programa sea más rápido"),
                ("To print the call stack", "Imprimir la pila de llamadas"),
            ],
            0,
            "Correct. Without a base case, the recursive calls never stop.",
            "Correcto. Sin un caso base, las llamadas recursivas nunca se detienen.",
            "Not quite. The base case is about termination, not speed.",
            "No exactamente. El caso base trata de la terminación, no de la velocidad.",
        ),
        mistakes_en=[
            "Forgetting the base case or placing it after the recursive call.",
            "Calling with the same input, so no progress is made.",
            "Using recursion for a deep linear problem where a loop is safer.",
        ],
        mistakes_es=[
            "Olvidar el caso base o colocarlo después de la llamada recursiva.",
            "Llamar con la misma entrada, sin avanzar.",
            "Usar recursión para un problema lineal profundo donde un bucle es más seguro.",
        ],
        tips_en=[
            "Write the base case before the recursive case.",
            "Trace the first three calls and the first return.",
            "If the recursive call is the last action, consider whether a loop is clearer.",
        ],
        tips_es=[
            "Escribe el caso base antes del caso recursivo.",
            "Traza las tres primeras llamadas y el primer retorno.",
            "Si la llamada recursiva es la última acción, considera si un bucle es más claro.",
        ],
        review=[
            review_card(
                "What two parts must every recursion have?",
                "¿Qué dos partes debe tener toda recursión?",
                "A base case and a recursive case that makes progress toward it.",
                "Un caso base y un caso recursivo que avance hacia él.",
            ),
            review_card(
                "When is a loop a better choice?",
                "¿Cuándo es mejor un bucle?",
                "For simple linear repetition or when recursion depth could overflow the stack.",
                "Para repetición lineal simple o cuando la profundidad podría desbordar la pila.",
            ),
        ],
    ),
    lesson(
        slug="control-flow",
        track_slug="bootcamp-day-2",
        day=2,
        position=2,
        minutes=35,
        title_en="Control flow: decisions and repetition",
        title_es="Flujo de control: decisiones y repetición",
        summary_en="Choose a branch with if, repeat with while or for, and stop for a reason.",
        summary_es="Elige una rama con if, repite con while o for y detente por una razón.",
        objectives_en=[
            "Write if/elif/else branches that cover every case.",
            "Choose between for and while for a repetition task.",
            "Use break and continue deliberately, not as a patch.",
        ],
        objectives_es=[
            "Escribir ramas if/elif/else que cubran todos los casos.",
            "Elegir entre for y while para una tarea repetitiva.",
            "Usar break y continue de forma deliberada, no como parche.",
        ],
        explanation_en=(
            "Control flow decides which statements run. An if statement evaluates a condition and takes one "
            "branch; elif adds mutually exclusive alternatives; else is the fallback. Conditions should be "
            "small and named when they are complex. A branch that no input can reach is dead code, and a "
            "missing else can leave a value unset.\n\n"
            "A for loop is best when you know the sequence: every item, a range, every row. A while loop is "
            "best when repetition depends on a condition that changes inside the loop. Every loop needs a "
            "stopping rule and progress toward it. break exits early; continue skips the rest of the current "
            "iteration. Both are useful, but if a loop needs several breaks to be readable, extract a function "
            "or rewrite the condition."
        ),
        explanation_es=(
            "El flujo de control decide qué instrucciones se ejecutan. Una sentencia if evalúa una condición y "
            "toma una rama; elif añade alternativas mutuamente excluyentes; else es el respaldo. Las condiciones "
            "deben ser pequeñas y tener nombre cuando son complejas. Una rama que ninguna entrada puede alcanzar "
            "es código muerto, y un else faltante puede dejar un valor sin asignar.\n\n"
            "Un bucle for es mejor cuando conoces la secuencia: cada elemento, un rango, cada fila. Un while es "
            "mejor cuando la repetición depende de una condición que cambia dentro del bucle. Todo bucle necesita "
            "una regla de parada y progreso hacia ella. break sale antes; continue salta el resto de la iteración "
            "actual. Ambos son útiles, pero si un bucle necesita varios break para ser legible, extrae una función "
            "o reescribe la condición."
        ),
        concepts=[
            concept(
                "Condition",
                "Condición",
                "An expression that evaluates to true or false and selects a branch.",
                "Una expresión que evalúa a verdadero o falso y selecciona una rama.",
            ),
            concept(
                "Iteration",
                "Iteración",
                "One pass through a loop body.",
                "Una pasada por el cuerpo de un bucle.",
            ),
            concept(
                "Sentinel",
                "Centinela",
                "A special value that signals the loop or input should stop.",
                "Un valor especial que indica que el bucle o la entrada deben detenerse.",
            ),
            concept(
                "Early exit",
                "Salida temprana",
                "Leaving a function or loop as soon as the answer is known.",
                "Salir de una función o bucle en cuanto se conoce la respuesta.",
            ),
        ],
        examples=[
            example(
                "Grade bands",
                "Bandas de calificación",
                "python",
                "score = 84\nif score >= 90:\n    grade = \"A\"\nelif score >= 80:\n    grade = \"B\"\nelif score >= 70:\n    grade = \"C\"\nelse:\n    grade = \"review\"\nprint(grade)",
                "Order matters: test the highest band first, or a 95 would match the wrong branch.",
                "El orden importa: prueba la banda más alta primero, o un 95 coincidiría con la rama equivocada.",
            ),
            example(
                "A bounded loop in C",
                "Un bucle acotado en C",
                "c",
                "int total = 0;\nfor (int i = 1; i <= 5; i++)\n{\n    total += i;\n}\nprintf(\"%d\\n\", total);",
                "The loop runs for i = 1, 2, 3, 4, 5 and then stops because the condition becomes false.",
                "El bucle se ejecuta para i = 1, 2, 3, 4, 5 y luego se detiene porque la condición se vuelve falsa.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Cover every case",
                "Cubre todos los casos",
                "List the possible inputs, then point to the branch that handles each one. Pause and name an input your current code ignores.",
                "Enumera las entradas posibles y señala la rama que maneja cada una. Pausa y nombra una entrada que tu código actual ignora.",
            ),
            notebook(
                "Prove termination",
                "Demuestra la terminación",
                "For a while loop, show the variable that changes and the value at which the condition becomes false. Continue when you can prove it stops.",
                "Para un while, muestra la variable que cambia y el valor en que la condición se vuelve falsa. Continúa cuando puedas probar que se detiene.",
            ),
            notebook(
                "Prefer clarity",
                "Prefiere la claridad",
                "If a reader needs a diagram to follow three breaks, the loop is too clever. Pause and describe a simpler condition.",
                "Si un lector necesita un diagrama para seguir tres break, el bucle es demasiado ingenioso. Pausa y describe una condición más simple.",
            ),
        ],
        exercises=[
            exercise(
                "Write fizzbuzz for 1 to 20: print Fizz for multiples of 3, Buzz for multiples of 5, and FizzBuzz for both.",
                "Escribe fizzbuzz del 1 al 20: imprime Fizz para múltiplos de 3, Buzz para múltiplos de 5 y FizzBuzz para ambos.",
                "Check the both-case first. Otherwise the 3 branch will swallow multiples of 15.",
                "Comprueba primero el caso de ambos. De lo contrario, la rama de 3 se comerá los múltiplos de 15.",
                "if n % 15 == 0: FizzBuzz; elif n % 3 == 0: Fizz; elif n % 5 == 0: Buzz; else: n.",
                "if n % 15 == 0: FizzBuzz; elif n % 3 == 0: Fizz; elif n % 5 == 0: Buzz; else: n.",
            ),
            exercise(
                "Rewrite a while loop that reads prices until zero so that it rejects negative prices without using break.",
                "Reescribe un while que lee precios hasta cero para que rechace precios negativos sin usar break.",
                "Use a condition that combines the sentinel and validity, or use continue with a clear comment.",
                "Usa una condición que combine el centinela y la validez, o usa continue con un comentario claro.",
                "while price != 0: if price < 0: show error; else: add price; read next price.",
                "while price != 0: si price < 0: mostrar error; si no: sumar price; leer el siguiente precio.",
            ),
        ],
        quiz_data=quiz(
            "Which loop is the best fit when you must process every item in a list?",
            "¿Qué bucle encaja mejor cuando debes procesar cada elemento de una lista?",
            [("for", "for"), ("while True with no exit", "while True sin salida"), ("if", "if")],
            0,
            "Correct. A for loop expresses 'for each item' directly and keeps the stopping rule visible.",
            "Correcto. Un for expresa 'para cada elemento' directamente y mantiene visible la regla de parada.",
            "Not quite. An infinite while is not a fit for a known sequence, and if is not a loop.",
            "No exactamente. Un while infinito no encaja con una secuencia conocida, e if no es un bucle.",
        ),
        mistakes_en=[
            "Using = instead of == in a condition.",
            "Forgetting to update the loop variable inside a while.",
            "Writing overlapping branches in the wrong order.",
        ],
        mistakes_es=[
            "Usar = en lugar de == en una condición.",
            "Olvidar actualizar la variable del bucle dentro de un while.",
            "Escribir ramas superpuestas en el orden equivocado.",
        ],
        tips_en=[
            "Write the stopping condition before the loop body.",
            "Test the boundary values, not only the middle.",
            "Use a named boolean when a condition becomes long.",
        ],
        tips_es=[
            "Escribe la condición de parada antes del cuerpo del bucle.",
            "Prueba los valores límite, no solo el centro.",
            "Usa un booleano con nombre cuando una condición se alarga.",
        ],
        review=[
            review_card(
                "When is while better than for?",
                "¿Cuándo es mejor while que for?",
                "When the number of repetitions is unknown and depends on a changing condition.",
                "Cuando el número de repeticiones es desconocido y depende de una condición cambiante.",
            ),
            review_card(
                "What must every loop guarantee?",
                "¿Qué debe garantizar todo bucle?",
                "Progress toward a stopping condition.",
                "Progreso hacia una condición de parada.",
            ),
        ],
    ),
    lesson(
        slug="structures",
        track_slug="bootcamp-day-3",
        day=3,
        position=0,
        minutes=35,
        title_en="Structures: arrays, records, lists, and maps",
        title_es="Estructuras: arreglos, registros, listas y mapas",
        summary_en="Choose a container that matches how you need to find, add, and update data.",
        summary_es="Elige un contenedor que encaje con cómo necesitas encontrar, añadir y actualizar datos.",
        objectives_en=[
            "Use an array or list for an ordered sequence.",
            "Use a record or dictionary for named fields.",
            "Explain the cost of searching an unsorted list.",
        ],
        objectives_es=[
            "Usar un arreglo o lista para una secuencia ordenada.",
            "Usar un registro o diccionario para campos con nombre.",
            "Explicar el coste de buscar en una lista sin ordenar.",
        ],
        explanation_en=(
            "A data structure is a container plus rules for using it. An array stores items in order and "
            "accesses them by index; a list usually adds resizing and convenient methods. A record groups named "
            "fields into one value: a student has a name, an id, and scores. In C that is a struct; in Python it "
            "is often a dictionary or a dataclass. A map (dictionary) answers 'what value belongs to this key?' "
            "quickly, but it does not preserve the order of insertion unless the language says so.\n\n"
            "Choose by the question you ask most often. If you need the third item, use an index. If you need "
            "'the student with id 42', use a map. If you need to preserve order and scan every item, a list is "
            "fine. Mixing a list of dictionaries is common: each record has named fields, and the list keeps "
            "order. Search cost matters: scanning an unsorted list is linear, while a map lookup is usually "
            "constant on average."
        ),
        explanation_es=(
            "Una estructura de datos es un contenedor más reglas de uso. Un arreglo guarda elementos en orden y "
            "los accede por índice; una lista suele añadir redimensionamiento y métodos cómodos. Un registro "
            "agrupa campos con nombre en un valor: un estudiante tiene nombre, id y notas. En C es un struct; en "
            "Python suele ser un diccionario o un dataclass. Un mapa (diccionario) responde rápido 'qué valor "
            "pertenece a esta clave', pero no conserva el orden de inserción salvo que el lenguaje lo garantice.\n\n"
            "Elige según la pregunta que haces más. Si necesitas el tercer elemento, usa un índice. Si necesitas "
            "'el estudiante con id 42', usa un mapa. Si necesitas conservar orden y recorrer todo, una lista está "
            "bien. Es común una lista de diccionarios: cada registro tiene campos con nombre y la lista conserva "
            "el orden. El coste de búsqueda importa: recorrer una lista sin ordenar es lineal, mientras que buscar "
            "en un mapa suele ser constante en promedio."
        ),
        concepts=[
            concept(
                "Array",
                "Arreglo",
                "A fixed or indexed sequence with fast access by position.",
                "Una secuencia indexada con acceso rápido por posición.",
            ),
            concept(
                "Record",
                "Registro",
                "A group of named fields treated as one value.",
                "Un grupo de campos con nombre tratado como un solo valor.",
            ),
            concept(
                "Map",
                "Mapa",
                "A key-value container optimized for lookup by key.",
                "Un contenedor clave-valor optimizado para buscar por clave.",
            ),
            concept(
                "Trade-off",
                "Compromiso",
                "A structure makes some operations fast and others slower or more memory-hungry.",
                "Una estructura hace rápidas algunas operaciones y más lentas otras, o consume más memoria.",
            ),
        ],
        examples=[
            example(
                "A student record in C",
                "Un registro de estudiante en C",
                "c",
                "typedef struct\n{\n    char name[40];\n    int id;\n    int score;\n} Student;\n\nStudent s = {\"Ada\", 42, 95};\nprintf(\"%s: %d\\n\", s.name, s.score);",
                "The struct keeps related fields together. The dot operator reads a field.",
                "El struct mantiene juntos los campos relacionados. El operador punto lee un campo.",
            ),
            example(
                "A map of records in Python",
                "Un mapa de registros en Python",
                "python",
                "students = {\n    42: {\"name\": \"Ada\", \"score\": 95},\n    7: {\"name\": \"Linus\", \"score\": 88},\n}\nprint(students[42][\"score\"])  # 95",
                "Lookup by id is direct. A list would require scanning until the id matched.",
                "La búsqueda por id es directa. Una lista requeriría recorrer hasta que coincidiera el id.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Start from the question",
                "Empieza por la pregunta",
                "Write the three questions you will ask the data most often. Pause and choose the structure that answers the most important one directly.",
                "Escribe las tres preguntas que harás más a menudo a los datos. Pausa y elige la estructura que responda directamente la más importante.",
            ),
            notebook(
                "Name the fields",
                "Nombra los campos",
                "A record without names becomes a list of mysterious positions. Pause and name each field in one student record.",
                "Un registro sin nombres se vuelve una lista de posiciones misteriosas. Pausa y nombra cada campo de un registro de estudiante.",
            ),
            notebook(
                "Accept the trade-off",
                "Acepta el compromiso",
                "Fast lookup usually costs memory or ordering. Say which cost you accept and why. Continue when the choice is explicit.",
                "La búsqueda rápida suele costar memoria u orden. Di qué coste aceptas y por qué. Continúa cuando la elección sea explícita.",
            ),
        ],
        exercises=[
            exercise(
                "Model a playlist: title, artist, duration, and a flag for favorite. Choose a structure and explain how you would find all favorites.",
                "Modela una lista de reproducción: título, artista, duración y una marca de favorito. Elige una estructura y explica cómo encontrarías todos los favoritos.",
                "A list of records preserves play order. To find favorites, filter the list by the flag.",
                "Una lista de registros conserva el orden de reproducción. Para encontrar favoritos, filtra la lista por la marca.",
                "A list of dictionaries; iterate and keep records where favorite is true. If lookups by title dominate, add a title map.",
                "Una lista de diccionarios; recorre y conserva los registros con favorite verdadero. Si dominan las búsquedas por título, añade un mapa por título.",
            ),
            exercise(
                "You have 10,000 orders and must answer 'find order 8123' thousands of times. Compare a list scan with a dictionary keyed by order id.",
                "Tienes 10,000 pedidos y debes responder 'busca el pedido 8123' miles de veces. Compara un recorrido de lista con un diccionario por id de pedido.",
                "A list scan may inspect every order. A dictionary jumps to the key.",
                "Un recorrido de lista puede inspeccionar todos los pedidos. Un diccionario salta a la clave.",
                "The dictionary is the better fit: average constant lookup versus linear scan.",
                "El diccionario encaja mejor: búsqueda constante en promedio frente a recorrido lineal.",
            ),
        ],
        quiz_data=quiz(
            "Which structure is the best fit for looking up a value by a unique id?",
            "¿Qué estructura encaja mejor para buscar un valor por un id único?",
            [("A map or dictionary", "Un mapa o diccionario"), ("A single integer", "Un entero solo"), ("A boolean", "Un booleano")],
            0,
            "Correct. A map is designed for key-based lookup.",
            "Correcto. Un mapa está diseñado para búsquedas por clave.",
            "Not quite. Integers and booleans store one value, not a collection of records.",
            "No exactamente. Enteros y booleanos guardan un valor, no una colección de registros.",
        ),
        mistakes_en=[
            "Using parallel arrays for related fields and letting them drift out of sync.",
            "Choosing a list for frequent id lookups and scanning it every time.",
            "Assuming every map preserves insertion order.",
        ],
        mistakes_es=[
            "Usar arreglos paralelos para campos relacionados y dejar que se desincronicen.",
            "Elegir una lista para búsquedas frecuentes por id y recorrerla cada vez.",
            "Suponer que todo mapa conserva el orden de inserción.",
        ],
        tips_en=[
            "Write one sample record before choosing the container.",
            "Name fields after meaning, not position.",
            "Measure before optimizing a structure you have not tested.",
        ],
        tips_es=[
            "Escribe un registro de ejemplo antes de elegir el contenedor.",
            "Nombra los campos por su significado, no por su posición.",
            "Mide antes de optimizar una estructura que no has probado.",
        ],
        review=[
            review_card(
                "When is a map better than a list?",
                "¿Cuándo es mejor un mapa que una lista?",
                "When lookups by a unique key dominate and order is secondary.",
                "Cuando dominan las búsquedas por clave única y el orden es secundario.",
            ),
            review_card(
                "What is a record?",
                "¿Qué es un registro?",
                "A group of named fields treated as one value.",
                "Un grupo de campos con nombre tratado como un solo valor.",
            ),
        ],
    ),
    lesson(
        slug="algorithms-search-sort-big-o",
        track_slug="bootcamp-day-3",
        day=3,
        position=1,
        minutes=40,
        title_en="Search, sort, and Big O",
        title_es="Búsqueda, ordenamiento y Big O",
        summary_en="Compare algorithms by how their work grows, not by how fast one small run feels.",
        summary_es="Compara algoritmos por cómo crece su trabajo, no por lo rápido que se siente una ejecución pequeña.",
        objectives_en=[
            "Trace linear and binary search on the same data.",
            "Explain why sorting enables faster search.",
            "Read common Big O classes and connect them to loops.",
        ],
        objectives_es=[
            "Trazar búsqueda lineal y binaria sobre los mismos datos.",
            "Explicar por qué ordenar permite buscar más rápido.",
            "Leer clases comunes de Big O y conectarlas con bucles.",
        ],
        explanation_en=(
            "An algorithm is a finite procedure for solving a problem. Linear search checks items one by one, "
            "so its work grows with the list length. Binary search requires sorted data: it checks the middle, "
            "then discards half. That halving is why binary search is O(log n) while linear search is O(n). "
            "Sorting first costs O(n log n) for good general algorithms, but it pays off when you search many "
            "times.\n\n"
            "Big O describes the growth of the dominant work as input size increases. It ignores constants and "
            "smaller terms because they matter less at scale. A single loop is usually O(n), a loop inside a "
            "loop is O(n squared), and halving the problem each step is O(log n). Bubble sort is easy to trace "
            "but O(n squared); merge sort splits, sorts, and merges in O(n log n). Choose the simplest algorithm "
            "that meets the real constraints, and measure before optimizing."
        ),
        explanation_es=(
            "Un algoritmo es un procedimiento finito para resolver un problema. La búsqueda lineal revisa "
            "elemento por elemento, así que su trabajo crece con la longitud. La búsqueda binaria requiere datos "
            "ordenados: revisa el medio y descarta la mitad. Esa división explica por qué es O(log n) frente a "
            "O(n). Ordenar primero cuesta O(n log n) con buenos algoritmos generales, pero compensa si buscas "
            "muchas veces.\n\n"
            "Big O describe el crecimiento del trabajo dominante cuando crece la entrada. Ignora constantes y "
            "términos menores porque importan menos a escala. Un bucle simple suele ser O(n), un bucle dentro de "
            "otro es O(n al cuadrado) y dividir el problema a la mitad es O(log n). Bubble sort es fácil de trazar "
            "pero O(n al cuadrado); merge sort divide, ordena y combina en O(n log n). Elige el algoritmo más "
            "simple que cumpla las restricciones reales y mide antes de optimizar."
        ),
        concepts=[
            concept(
                "Linear search",
                "Búsqueda lineal",
                "Inspect each item until found; O(n) in the worst case.",
                "Inspecciona cada elemento hasta encontrarlo; O(n) en el peor caso.",
            ),
            concept(
                "Binary search",
                "Búsqueda binaria",
                "Repeatedly halve a sorted range; O(log n).",
                "Divide repetidamente un rango ordenado; O(log n).",
            ),
            concept(
                "Big O",
                "Big O",
                "A notation for the upper growth rate of an algorithm as input grows.",
                "Una notación para la tasa de crecimiento superior de un algoritmo al crecer la entrada.",
            ),
            concept(
                "Stable sort",
                "Ordenamiento estable",
                "A sort that preserves the relative order of equal keys.",
                "Un ordenamiento que conserva el orden relativo de claves iguales.",
            ),
        ],
        examples=[
            example(
                "Binary search",
                "Búsqueda binaria",
                "python",
                "def binary_search(items, target):\n    low, high = 0, len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        if items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1",
                "Each pass removes half the remaining range. The sorted precondition is part of the contract.",
                "Cada paso elimina la mitad del rango restante. La precondición de orden forma parte del contrato.",
            ),
            example(
                "Loop growth",
                "Crecimiento de bucles",
                "text",
                "one loop over n        -> O(n)\nnested loop over n     -> O(n^2)\nhalving n each step    -> O(log n)\nsort then binary search -> O(n log n) + O(log n)",
                "Count how many times the dominant operation runs as n doubles.",
                "Cuenta cuántas veces se ejecuta la operación dominante cuando n se duplica.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Count the work",
                "Cuenta el trabajo",
                "For a list of eight items, linear search may check eight; binary search checks at most four. Pause and write both counts for sixteen items.",
                "Para una lista de ocho elementos, la búsqueda lineal puede revisar ocho; la binaria revisa como máximo cuatro. Pausa y escribe ambos conteos para dieciséis.",
            ),
            notebook(
                "State the precondition",
                "Declara la precondición",
                "Binary search is only correct on sorted data. Say the precondition aloud before using the algorithm. Continue when the contract is clear.",
                "La búsqueda binaria solo es correcta con datos ordenados. Di la precondición en voz alta antes de usar el algoritmo. Continúa cuando el contrato esté claro.",
            ),
            notebook(
                "Ignore the constant",
                "Ignora la constante",
                "A fast O(n) loop can beat a slow O(log n) call for tiny inputs, but growth wins at scale. Pause and name one case where the constant matters.",
                "Un bucle O(n) rápido puede vencer a una llamada O(log n) lenta con entradas pequeñas, pero el crecimiento gana a escala. Pausa y nombra un caso donde la constante importe.",
            ),
        ],
        exercises=[
            exercise(
                "Trace binary search for target 7 in [1, 3, 5, 7, 9, 11]. List low, high, and mid at each step.",
                "Traza la búsqueda binaria para el objetivo 7 en [1, 3, 5, 7, 9, 11]. Enumera low, high y mid en cada paso.",
                "Start with low 0, high 5, mid 2. Compare items[2] with 7 and move the correct boundary.",
                "Empieza con low 0, high 5, mid 2. Compara items[2] con 7 y mueve el límite correcto.",
                "mid 2 (5) -> low 3; mid 4 (9) -> high 4? Recompute: low 3, high 5, mid 4 (9) -> high 3; mid 3 (7) found.",
                "mid 2 (5) -> low 3; mid 4 (9) -> high 4? Recalcula: low 3, high 5, mid 4 (9) -> high 3; mid 3 (7) encontrado.",
            ),
            exercise(
                "A program searches a 1,000,000-item sorted list 1,000 times. Compare linear search with binary search and state the rough work.",
                "Un programa busca 1,000 veces en una lista ordenada de 1,000,000 de elementos. Compara búsqueda lineal y binaria e indica el trabajo aproximado.",
                "Linear is about 1,000,000 checks per search; binary is about 20 because 2^20 is near a million.",
                "La lineal es cerca de 1,000,000 de comprobaciones por búsqueda; la binaria cerca de 20 porque 2^20 se acerca a un millón.",
                "Linear: about 1 billion checks. Binary: about 20,000 checks. Sorting first is worth it for repeated searches.",
                "Lineal: cerca de mil millones de comprobaciones. Binaria: cerca de 20,000. Ordenar primero vale la pena para búsquedas repetidas.",
            ),
        ],
        quiz_data=quiz(
            "What is the time complexity of binary search on a sorted list?",
            "¿Cuál es la complejidad temporal de la búsqueda binaria en una lista ordenada?",
            [("O(log n)", "O(log n)"), ("O(n)", "O(n)"), ("O(n^2)", "O(n^2)")],
            0,
            "Correct. Each step halves the remaining range.",
            "Correcto. Cada paso divide a la mitad el rango restante.",
            "Not quite. O(n) describes a linear scan.",
            "No exactamente. O(n) describe un recorrido lineal.",
        ),
        mistakes_en=[
            "Running binary search on unsorted data.",
            "Confusing Big O with a stopwatch measurement.",
            "Optimizing a small input before confirming correctness.",
        ],
        mistakes_es=[
            "Ejecutar búsqueda binaria sobre datos sin ordenar.",
            "Confundir Big O con una medición de cronómetro.",
            "Optimizar una entrada pequeña antes de confirmar la corrección.",
        ],
        tips_en=[
            "Write the sorted precondition in the function comment.",
            "Trace boundary cases: first item, last item, missing item.",
            "Count loop iterations instead of guessing.",
        ],
        tips_es=[
            "Escribe la precondición de orden en el comentario de la función.",
            "Traza casos límite: primer elemento, último, elemento ausente.",
            "Cuenta las iteraciones en lugar de adivinar.",
        ],
        review=[
            review_card(
                "Why is binary search O(log n)?",
                "¿Por qué la búsqueda binaria es O(log n)?",
                "Each comparison halves the remaining search space.",
                "Cada comparación divide a la mitad el espacio de búsqueda restante.",
            ),
            review_card(
                "What is the cost of a nested loop?",
                "¿Cuál es el coste de un bucle anidado?",
                "Usually O(n squared) when both loops depend on n.",
                "Normalmente O(n al cuadrado) cuando ambos bucles dependen de n.",
            ),
        ],
    ),
    lesson(
        slug="sql-first-queries",
        track_slug="bootcamp-day-3",
        day=3,
        position=2,
        minutes=35,
        title_en="First SQL queries: SELECT, WHERE, and ORDER BY",
        title_es="Primeras consultas SQL: SELECT, WHERE y ORDER BY",
        summary_en="Ask a precise question about a table and let the database return only the rows you need.",
        summary_es="Formula una pregunta precisa sobre una tabla y deja que la base de datos devuelva solo las filas necesarias.",
        objectives_en=[
            "Select columns and rows with SELECT and WHERE.",
            "Sort and limit a result set deterministically.",
            "Recognize NULL and use IS NULL correctly.",
        ],
        objectives_es=[
            "Seleccionar columnas y filas con SELECT y WHERE.",
            "Ordenar y limitar un resultado de forma determinista.",
            "Reconocer NULL y usar IS NULL correctamente.",
        ],
        explanation_en=(
            "SQL is declarative: you describe the result, not the loop that produces it. SELECT names the "
            "columns, FROM names the table, and WHERE filters rows. ORDER BY sorts the result, and LIMIT caps "
            "how many rows come back. Without ORDER BY, the database makes no promise about row order, even if "
            "a small test happened to look sorted.\n\n"
            "NULL means 'unknown', not zero and not an empty string. Comparisons with NULL produce unknown, so "
            "use IS NULL or IS NOT NULL. Quote text values, and use parameters instead of pasting user input "
            "into the query. A query should answer one clear question. If it needs several unrelated filters, "
            "write several queries or explain the business rule first."
        ),
        explanation_es=(
            "SQL es declarativo: describes el resultado, no el bucle que lo produce. SELECT nombra las columnas, "
            "FROM nombra la tabla y WHERE filtra filas. ORDER BY ordena el resultado y LIMIT limita cuántas filas "
            "vuelven. Sin ORDER BY, la base de datos no promete el orden, aunque una prueba pequeña pareciera "
            "ordenada.\n\n"
            "NULL significa 'desconocido', no cero ni cadena vacía. Las comparaciones con NULL producen "
            "desconocido, así que usa IS NULL o IS NOT NULL. Entrecomilla el texto y usa parámetros en lugar de "
            "pegar entrada del usuario en la consulta. Una consulta debe responder una pregunta clara. Si "
            "necesita varios filtros no relacionados, escribe varias consultas o explica primero la regla de "
            "negocio."
        ),
        concepts=[
            concept(
                "Projection",
                "Proyección",
                "Choosing which columns appear in the result.",
                "Elegir qué columnas aparecen en el resultado.",
            ),
            concept(
                "Filter",
                "Filtro",
                "A WHERE condition that keeps only matching rows.",
                "Una condición WHERE que conserva solo las filas coincidentes.",
            ),
            concept(
                "NULL",
                "NULL",
                "An unknown or missing value, handled with IS NULL rather than = NULL.",
                "Un valor desconocido o ausente, manejado con IS NULL en lugar de = NULL.",
            ),
            concept(
                "Deterministic order",
                "Orden determinista",
                "The same query returns rows in the same order because ORDER BY specifies it.",
                "La misma consulta devuelve filas en el mismo orden porque ORDER BY lo especifica.",
            ),
        ],
        examples=[
            example(
                "Filter and sort",
                "Filtrar y ordenar",
                "sql",
                "SELECT name, score\nFROM students\nWHERE score >= 80\nORDER BY score DESC, name ASC\nLIMIT 10;",
                "The result keeps only passing scores, highest first, with names breaking ties.",
                "El resultado conserva solo notas aprobatorias, de mayor a menor, con los nombres para desempatar.",
            ),
            example(
                "Find missing data",
                "Encontrar datos faltantes",
                "sql",
                "SELECT id, name\nFROM students\nWHERE email IS NULL;",
                "IS NULL is the correct test. email = NULL would not match any row.",
                "IS NULL es la prueba correcta. email = NULL no coincidiría con ninguna fila.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "State the question",
                "Formula la pregunta",
                "Say the question in plain language: which columns, which rows, in what order. Pause and write it before touching SQL.",
                "Di la pregunta en lenguaje sencillo: qué columnas, qué filas, en qué orden. Pausa y escríbela antes de tocar SQL.",
            ),
            notebook(
                "Filter one rule at a time",
                "Filtra una regla a la vez",
                "Start with one WHERE condition, check the rows, then add the next. Continue when each rule is independently verified.",
                "Empieza con una condición WHERE, revisa las filas y añade la siguiente. Continúa cuando cada regla esté verificada por separado.",
            ),
            notebook(
                "Never trust unordered output",
                "Nunca confíes en la salida sin orden",
                "If the order matters, write ORDER BY. Pause and name a report where unordered rows would confuse a reader.",
                "Si el orden importa, escribe ORDER BY. Pausa y nombra un informe donde filas sin orden confundirían al lector.",
            ),
        ],
        exercises=[
            exercise(
                "Write a query for the names and emails of active users created after 2026-01-01, newest first.",
                "Escribe una consulta para los nombres y correos de usuarios activos creados después del 2026-01-01, los más nuevos primero.",
                "Use WHERE active = 1 AND created_at > '2026-01-01'. Add ORDER BY created_at DESC.",
                "Usa WHERE active = 1 AND created_at > '2026-01-01'. Añade ORDER BY created_at DESC.",
                "SELECT name, email FROM users WHERE active = 1 AND created_at > '2026-01-01' ORDER BY created_at DESC;",
                "SELECT name, email FROM users WHERE active = 1 AND created_at > '2026-01-01' ORDER BY created_at DESC;",
            ),
            exercise(
                "Explain why WHERE email = NULL returns no rows and rewrite the query.",
                "Explica por qué WHERE email = NULL no devuelve filas y reescribe la consulta.",
                "NULL is unknown, so equality is unknown rather than true.",
                "NULL es desconocido, así que la igualdad es desconocida en lugar de verdadera.",
                "Use WHERE email IS NULL; SQL has a special predicate for missing values.",
                "Usa WHERE email IS NULL; SQL tiene un predicado especial para valores faltantes.",
            ),
        ],
        quiz_data=quiz(
            "Which clause filters rows in a SQL query?",
            "¿Qué cláusula filtra filas en una consulta SQL?",
            [("WHERE", "WHERE"), ("ORDER BY", "ORDER BY"), ("SELECT", "SELECT")],
            0,
            "Correct. WHERE keeps rows that satisfy a condition.",
            "Correcto. WHERE conserva las filas que cumplen una condición.",
            "Not quite. ORDER BY sorts, and SELECT chooses columns.",
            "No exactamente. ORDER BY ordena y SELECT elige columnas.",
        ),
        mistakes_en=[
            "Comparing with = NULL instead of IS NULL.",
            "Assuming rows are sorted without ORDER BY.",
            "Building a query by concatenating untrusted input.",
        ],
        mistakes_es=[
            "Comparar con = NULL en lugar de IS NULL.",
            "Suponer que las filas están ordenadas sin ORDER BY.",
            "Construir una consulta concatenando entrada no confiable.",
        ],
        tips_en=[
            "Write the plain-language question above every query.",
            "Test with an empty table and a single row.",
            "Use parameters for every value that comes from a user.",
        ],
        tips_es=[
            "Escribe la pregunta en lenguaje sencillo encima de cada consulta.",
            "Prueba con una tabla vacía y con una sola fila.",
            "Usa parámetros para todo valor que venga de un usuario.",
        ],
        review=[
            review_card(
                "What does NULL mean?",
                "¿Qué significa NULL?",
                "An unknown or missing value, not zero or an empty string.",
                "Un valor desconocido o ausente, no cero ni cadena vacía.",
            ),
            review_card(
                "Why add ORDER BY?",
                "¿Por qué añadir ORDER BY?",
                "To make the row order deterministic and meaningful to the reader.",
                "Para hacer que el orden de las filas sea determinista y significativo para el lector.",
            ),
        ],
    ),
    lesson(
        slug="pointers-memory",
        track_slug="bootcamp-day-4",
        day=4,
        position=0,
        minutes=40,
        title_en="Pointers, memory, and safety",
        title_es="Punteros, memoria y seguridad",
        summary_en="See how a value lives at an address, and why lifetime and bounds are safety contracts.",
        summary_es="Ve cómo un valor vive en una dirección y por qué la vida útil y los límites son contratos de seguridad.",
        objectives_en=[
            "Explain an address, a pointer, and dereferencing.",
            "Distinguish stack allocation from heap allocation.",
            "Name the causes of leaks and buffer overflows.",
        ],
        objectives_es=[
            "Explicar una dirección, un puntero y el desreferenciado.",
            "Distinguir la asignación en pila de la asignación en montículo.",
            "Nombrar las causas de fugas y desbordamientos de búfer.",
        ],
        explanation_en=(
            "Memory is a large numbered sequence of bytes. A variable occupies some bytes at an address, and a "
            "pointer stores that address. In C, &x gives the address and *p reads or writes the value at that "
            "address. The pointer does not own the value; it only refers to a location. If the location is "
            "freed or out of bounds, the pointer becomes a bug even though its bits still look valid.\n\n"
            "Local variables usually live on the stack and disappear when the function returns. Heap memory "
            "is requested explicitly, for example with malloc, and must be released with free. Forgetting free "
            "leaks memory; using it after free is undefined behavior; writing past an array's end is a buffer "
            "overflow. Languages with garbage collection remove some of this burden, but they do not remove "
            "the need to understand lifetime, ownership, and bounds."
        ),
        explanation_es=(
            "La memoria es una gran secuencia numerada de bytes. Una variable ocupa algunos bytes en una "
            "dirección, y un puntero guarda esa dirección. En C, &x da la dirección y *p lee o escribe el valor "
            "en esa dirección. El puntero no posee el valor; solo se refiere a una ubicación. Si la ubicación se "
            "libera o queda fuera de límites, el puntero se vuelve un error aunque sus bits parezcan válidos.\n\n"
            "Las variables locales suelen vivir en la pila y desaparecen al retornar la función. La memoria del "
            "montículo se solicita explícitamente, por ejemplo con malloc, y debe liberarse con free. Olvidar "
            "free filtra memoria; usarla después de free es comportamiento indefinido; escribir más allá del "
            "arreglo es un desbordamiento de búfer. Los lenguajes con recolección de basura eliminan parte de "
            "esta carga, pero no eliminan la necesidad de entender vida útil, propiedad y límites."
        ),
        concepts=[
            concept(
                "Address",
                "Dirección",
                "The numeric location of a byte or value in memory.",
                "La ubicación numérica de un byte o valor en memoria.",
            ),
            concept(
                "Dereference",
                "Desreferenciar",
                "Reading or writing the value that a pointer points to.",
                "Leer o escribir el valor al que apunta un puntero.",
            ),
            concept(
                "Lifetime",
                "Vida útil",
                "The period during which a value may legally be used.",
                "El periodo durante el cual un valor puede usarse legalmente.",
            ),
            concept(
                "Bounds",
                "Límites",
                "The valid indexes or sizes of an allocation; crossing them is unsafe.",
                "Los índices o tamaños válidos de una asignación; cruzarlos es inseguro.",
            ),
        ],
        examples=[
            example(
                "Address and value",
                "Dirección y valor",
                "c",
                "int score = 95;\nint *p = &score;\nprintf(\"value=%d address=%p\\n\", *p, (void *)p);\n*p = 100;\nprintf(\"score=%d\\n\", score);",
                "p stores the address of score. Writing through *p changes the same value that score names.",
                "p guarda la dirección de score. Escribir mediante *p cambia el mismo valor que nombra score.",
            ),
            example(
                "Heap allocation",
                "Asignación en el montículo",
                "c",
                "int *values = malloc(3 * sizeof(int));\nif (values == NULL) return 1;\nvalues[0] = 10;\nvalues[1] = 20;\nvalues[2] = 30;\nfree(values);\nvalues = NULL;",
                "Check for allocation failure, stay within three elements, free once, and clear the pointer.",
                "Comprueba el fallo de asignación, mantente dentro de tres elementos, libera una vez y limpia el puntero.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Address versus value",
                "Dirección frente a valor",
                "Say: the pointer stores an address; dereferencing asks what lives there. Pause and explain why a pointer is not the value itself.",
                "Di: el puntero guarda una dirección; desreferenciar pregunta qué vive allí. Pausa y explica por qué un puntero no es el valor mismo.",
            ),
            notebook(
                "Who owns it",
                "Quién es el dueño",
                "For every allocation, name the owner and the release point. Pause and find one path where a free might be missed.",
                "Para cada asignación, nombra al dueño y el punto de liberación. Pausa y encuentra un camino donde se pueda omitir free.",
            ),
            notebook(
                "Respect the bounds",
                "Respeta los límites",
                "An array of three valid indexes is 0, 1, 2. Say the last valid index aloud before writing a loop. Continue when the bound is explicit.",
                "Un arreglo de tres índices válidos es 0, 1, 2. Di el último índice válido en voz alta antes de escribir un bucle. Continúa cuando el límite sea explícito.",
            ),
        ],
        exercises=[
            exercise(
                "Trace: int x = 4; int *p = &x; *p = *p + 3; printf(\"%d\", x); What is printed and why?",
                "Traza: int x = 4; int *p = &x; *p = *p + 3; printf(\"%d\", x); ¿Qué se imprime y por qué?",
                "*p and x name the same storage. Adding through the pointer updates x.",
                "*p y x nombran el mismo almacenamiento. Sumar mediante el puntero actualiza x.",
                "It prints 7, because the write through p changes the value stored at x's address.",
                "Imprime 7, porque la escritura mediante p cambia el valor guardado en la dirección de x.",
            ),
            exercise(
                "A function allocates an array, fills it, and returns without free. Describe the leak and propose two fixes.",
                "Una función asigna un arreglo, lo llena y retorna sin free. Describe la fuga y propone dos soluciones.",
                "Options: free before returning, or transfer ownership and document the caller's responsibility.",
                "Opciones: liberar antes de retornar o transferir la propiedad y documentar la responsabilidad de quien llama.",
                "Fix 1: free inside the function. Fix 2: return the pointer and document that the caller must free it.",
                "Solución 1: liberar dentro de la función. Solución 2: devolver el puntero y documentar que quien llama debe liberarlo.",
            ),
        ],
        quiz_data=quiz(
            "What does the & operator do in C?",
            "¿Qué hace el operador & en C?",
            [("It yields the address of a value", "Devuelve la dirección de un valor"), ("It frees memory", "Libera memoria"), ("It dereferences a pointer", "Desreferencia un puntero")],
            0,
            "Correct. &x produces the address where x is stored.",
            "Correcto. &x produce la dirección donde se guarda x.",
            "Not quite. Free releases memory, and * dereferences.",
            "No exactamente. free libera memoria y * desreferencia.",
        ),
        mistakes_en=[
            "Using a pointer after freeing its target.",
            "Writing one element past the end of an array.",
            "Returning the address of a local variable that is about to disappear.",
        ],
        mistakes_es=[
            "Usar un puntero después de liberar su objetivo.",
            "Escribir un elemento más allá del final de un arreglo.",
            "Devolver la dirección de una variable local que está a punto de desaparecer.",
        ],
        tips_en=[
            "Draw boxes for values and arrows for pointers.",
            "Set a pointer to NULL after free.",
            "Write the valid index range next to every array loop.",
        ],
        tips_es=[
            "Dibuja cajas para valores y flechas para punteros.",
            "Asigna NULL al puntero después de free.",
            "Escribe el rango de índices válidos junto a cada bucle de arreglo.",
        ],
        review=[
            review_card(
                "What is a pointer?",
                "¿Qué es un puntero?",
                "A value that stores a memory address.",
                "Un valor que guarda una dirección de memoria.",
            ),
            review_card(
                "What is a buffer overflow?",
                "¿Qué es un desbordamiento de búfer?",
                "Writing outside the valid bounds of an allocation.",
                "Escribir fuera de los límites válidos de una asignación.",
            ),
        ],
    ),
    lesson(
        slug="oop",
        track_slug="bootcamp-day-4",
        day=4,
        position=1,
        minutes=35,
        title_en="Object-oriented design",
        title_es="Diseño orientado a objetos",
        summary_en="Group state with behavior, protect invariants, and prefer composition to deep inheritance.",
        summary_es="Agrupa estado con comportamiento, protege invariantes y prefiere composición frente a herencia profunda.",
        objectives_en=[
            "Distinguish a class from an object.",
            "Use encapsulation to protect a valid state.",
            "Choose composition over inheritance for changing behavior.",
        ],
        objectives_es=[
            "Distinguir una clase de un objeto.",
            "Usar encapsulación para proteger un estado válido.",
            "Elegir composición sobre herencia para comportamiento cambiante.",
        ],
        explanation_en=(
            "A class is a blueprint; an object is one instance with its own state. Methods are behavior that "
            "reads or changes that state. Encapsulation means the object protects its invariants: a bank "
            "account should not allow a negative balance unless the domain says so. Expose operations, not raw "
            "fields that anyone can corrupt.\n\n"
            "Inheritance expresses an is-a relationship and can share behavior, but deep hierarchies become "
            "rigid. Composition expresses has-a: an order has a payment strategy, a report has a formatter. "
            "Prefer small objects with clear responsibilities. Polymorphism lets callers use the same operation "
            "on different implementations, which is useful when behavior varies but the contract stays stable."
        ),
        explanation_es=(
            "Una clase es un plano; un objeto es una instancia con su propio estado. Los métodos son "
            "comportamiento que lee o cambia ese estado. La encapsulación significa que el objeto protege sus "
            "invariantes: una cuenta bancaria no debería permitir un saldo negativo salvo que el dominio lo "
            "diga. Expón operaciones, no campos crudos que cualquiera pueda corromper.\n\n"
            "La herencia expresa una relación es-un y puede compartir comportamiento, pero las jerarquías "
            "profundas se vuelven rígidas. La composición expresa tiene-un: un pedido tiene una estrategia de "
            "pago, un informe tiene un formateador. Prefiere objetos pequeños con responsabilidades claras. El "
            "polimorfismo permite a quien llama usar la misma operación con implementaciones distintas, útil "
            "cuando el comportamiento varía pero el contrato se mantiene."
        ),
        concepts=[
            concept(
                "Class and object",
                "Clase y objeto",
                "A class defines fields and methods; an object is one instance with concrete values.",
                "Una clase define campos y métodos; un objeto es una instancia con valores concretos.",
            ),
            concept(
                "Encapsulation",
                "Encapsulación",
                "Hiding internal state behind operations that preserve valid invariants.",
                "Ocultar el estado interno tras operaciones que preservan invariantes válidos.",
            ),
            concept(
                "Composition",
                "Composición",
                "Building an object from smaller collaborators instead of inheriting all their behavior.",
                "Construir un objeto con colaboradores más pequeños en lugar de heredar todo su comportamiento.",
            ),
            concept(
                "Polymorphism",
                "Polimorfismo",
                "One interface, several implementations chosen at runtime.",
                "Una interfaz, varias implementaciones elegidas en tiempo de ejecución.",
            ),
        ],
        examples=[
            example(
                "A guarded account",
                "Una cuenta protegida",
                "python",
                "class Account:\n    def __init__(self, balance=0):\n        self._balance = balance\n\n    def withdraw(self, amount):\n        if amount <= 0 or amount > self._balance:\n            raise ValueError(\"invalid withdrawal\")\n        self._balance -= amount\n        return self._balance",
                "Callers cannot set an invalid balance directly. The method owns the rule.",
                "Quien llama no puede fijar un saldo inválido directamente. El método posee la regla.",
            ),
            example(
                "Composition in TypeScript",
                "Composición en TypeScript",
                "typescript",
                "interface Notifier { send(message: string): void }\n\nclass Order {\n  constructor(private notifier: Notifier) {}\n  confirm() { this.notifier.send(\"confirmed\"); }\n}",
                "Order has a notifier. Swapping email for SMS does not require an inheritance tree.",
                "Order tiene un notificador. Cambiar correo por SMS no requiere un árbol de herencia.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Protect the invariant",
                "Protege el invariante",
                "Name the rule that must always be true, such as 'balance is never negative'. Pause and write the method that enforces it.",
                "Nombra la regla que siempre debe cumplirse, como 'el saldo nunca es negativo'. Pausa y escribe el método que la hace cumplir.",
            ),
            notebook(
                "Prefer has-a",
                "Prefiere tiene-un",
                "If the relationship is 'uses' or 'has', composition is usually safer than inheritance. Continue when you can replace one behavior without editing the class.",
                "Si la relación es 'usa' o 'tiene', la composición suele ser más segura que la herencia. Continúa cuando puedas reemplazar un comportamiento sin editar la clase.",
            ),
            notebook(
                "Keep interfaces small",
                "Mantén interfaces pequeñas",
                "A caller should depend on the few operations it needs. Pause and remove one method that does not belong in the contract.",
                "Quien llama debe depender de las pocas operaciones que necesita. Pausa y elimina un método que no pertenezca al contrato.",
            ),
        ],
        exercises=[
            exercise(
                "Design a ShoppingCart with add_item, remove_item, and total. State the invariant and one invalid operation to reject.",
                "Diseña un ShoppingCart con add_item, remove_item y total. Declara el invariante y una operación inválida que rechazar.",
                "Quantities must stay non-negative. Reject removing more than the current quantity.",
                "Las cantidades deben permanecer no negativas. Rechaza eliminar más que la cantidad actual.",
                "Invariant: no negative quantity. add_item increases; remove_item rejects over-removal; total sums price times quantity.",
                "Invariante: ninguna cantidad negativa. add_item incrementa; remove_item rechaza el exceso; total suma precio por cantidad.",
            ),
            exercise(
                "Refactor a class that inherits EmailReport and SmsReport into a Report class that has a formatter and a sender.",
                "Refactoriza una clase que hereda EmailReport y SmsReport en una clase Report que tiene un formateador y un emisor.",
                "Identify the two axes of change: formatting and delivery. Inject both.",
                "Identifica los dos ejes de cambio: formato y entrega. Inyecta ambos.",
                "Report(formatter, sender) with send(data); EmailSender and SmsSender implement the same interface.",
                "Report(formatter, sender) con send(data); EmailSender y SmsSender implementan la misma interfaz.",
            ),
        ],
        quiz_data=quiz(
            "Which relationship is composition?",
            "¿Qué relación es composición?",
            [("A car has an engine", "Un coche tiene un motor"), ("A car is a vehicle", "Un coche es un vehículo"), ("A car is a color", "Un coche es un color")],
            0,
            "Correct. Has-a is composition; is-a is inheritance.",
            "Correcto. Tiene-un es composición; es-un es herencia.",
            "Not quite. 'Is a vehicle' describes inheritance, and color is not a subtype.",
            "No exactamente. 'Es un vehículo' describe herencia, y color no es un subtipo.",
        ),
        mistakes_en=[
            "Exposing public fields that let callers break invariants.",
            "Building deep inheritance trees for behavior that changes independently.",
            "Putting every helper method into one God object.",
        ],
        mistakes_es=[
            "Exponer campos públicos que permiten romper invariantes.",
            "Construir árboles de herencia profundos para comportamiento que cambia por separado.",
            "Poner todos los métodos auxiliares en un objeto Dios.",
        ],
        tips_en=[
            "Write the invariant as a sentence before the class.",
            "Start with composition; introduce inheritance only for a true is-a.",
            "Keep constructors small and validated.",
        ],
        tips_es=[
            "Escribe el invariante como una frase antes de la clase.",
            "Empieza con composición; introduce herencia solo para un es-un verdadero.",
            "Mantén los constructores pequeños y validados.",
        ],
        review=[
            review_card(
                "What is encapsulation?",
                "¿Qué es la encapsulación?",
                "Protecting state behind operations that preserve valid invariants.",
                "Proteger el estado tras operaciones que preservan invariantes válidos.",
            ),
            review_card(
                "When prefer composition?",
                "¿Cuándo preferir composición?",
                "When one object uses or contains another and behavior should be replaceable.",
                "Cuando un objeto usa o contiene otro y el comportamiento debe poder reemplazarse.",
            ),
        ],
    ),
    lesson(
        slug="functional-async",
        track_slug="bootcamp-day-4",
        day=4,
        position=2,
        minutes=40,
        title_en="Functional thinking and asynchronous work",
        title_es="Pensamiento funcional y trabajo asíncrono",
        summary_en="Transform data with pure functions, then coordinate work that finishes later.",
        summary_es="Transforma datos con funciones puras y luego coordina trabajo que termina después.",
        objectives_en=[
            "Use map, filter, and reduce to express a transformation.",
            "Explain immutability and why shared mutation is risky.",
            "Read async/await and describe what runs when.",
        ],
        objectives_es=[
            "Usar map, filter y reduce para expresar una transformación.",
            "Explicar la inmutabilidad y por qué la mutación compartida es riesgosa.",
            "Leer async/await y describir qué se ejecuta y cuándo.",
        ],
        explanation_en=(
            "Functional programming treats functions as values and prefers transformations over step-by-step "
            "mutation. map applies a function to every item, filter keeps items that pass a test, and reduce "
            "folds a list into one value. Pure functions are easier to test because the output depends only on "
            "the input. Immutability means creating a new value instead of changing a shared one, which removes "
            "a large class of bugs when several parts of a program read the same data.\n\n"
            "Asynchronous programming handles work that waits: network calls, files, timers. An async function "
            "returns a promise or coroutine immediately; the event loop continues other work until the result "
            "is ready. await pauses only the current function, not the whole program. Always handle rejection, "
            "set timeouts, and avoid sharing mutable state across pending tasks. Concurrency is not the same as "
            "parallelism: tasks can interleave on one thread."
        ),
        explanation_es=(
            "La programación funcional trata las funciones como valores y prefiere transformaciones a la mutación "
            "paso a paso. map aplica una función a cada elemento, filter conserva los que pasan una prueba y "
            "reduce pliega una lista en un valor. Las funciones puras son más fáciles de probar porque la salida "
            "depende solo de la entrada. La inmutabilidad significa crear un valor nuevo en lugar de cambiar uno "
            "compartido, lo que elimina una gran clase de errores cuando varias partes leen los mismos datos.\n\n"
            "La programación asíncrona maneja trabajo que espera: llamadas de red, archivos, temporizadores. Una "
            "función async devuelve una promesa o corrutina de inmediato; el bucle de eventos sigue con otro "
            "trabajo hasta que el resultado esté listo. await pausa solo la función actual, no todo el programa. "
            "Maneja siempre los rechazos, define tiempos de espera y evita compartir estado mutable entre tareas "
            "pendientes. Concurrencia no es lo mismo que paralelismo: las tareas pueden intercalarse en un hilo."
        ),
        concepts=[
            concept(
                "Pure transformation",
                "Transformación pura",
                "A function that maps input to output without changing external state.",
                "Una función que asigna entrada a salida sin cambiar estado externo.",
            ),
            concept(
                "Immutability",
                "Inmutabilidad",
                "Creating a new value instead of modifying a shared one.",
                "Crear un valor nuevo en lugar de modificar uno compartido.",
            ),
            concept(
                "Promise",
                "Promesa",
                "A placeholder for a future value or error.",
                "Un marcador para un valor o error futuro.",
            ),
            concept(
                "Event loop",
                "Bucle de eventos",
                "The scheduler that resumes callbacks when waiting work completes.",
                "El planificador que reanuda callbacks cuando termina el trabajo en espera.",
            ),
        ],
        examples=[
            example(
                "Map, filter, reduce",
                "Map, filter, reduce",
                "javascript",
                "const prices = [12, 5, 20, 8];\nconst total = prices\n  .filter(price => price >= 10)\n  .map(price => price * 1.1)\n  .reduce((sum, price) => sum + price, 0);\nconsole.log(total.toFixed(2)); // 35.20",
                "Each step returns a new array; the original prices array is untouched.",
                "Cada paso devuelve un arreglo nuevo; el arreglo original prices no se toca.",
            ),
            example(
                "Await a result",
                "Esperar un resultado",
                "javascript",
                "async function loadUser(id) {\n  const response = await fetch(`/api/users/${id}`);\n  if (!response.ok) throw new Error(`HTTP ${response.status}`);\n  return response.json();\n}",
                "The function pauses at await, but the event loop can run other work. Errors must be caught by the caller.",
                "La función se pausa en await, pero el bucle de eventos puede ejecutar otro trabajo. Quien llama debe capturar los errores.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the transformation",
                "Nombra la transformación",
                "Say: from this list, keep these items, turn each into that, and combine into one result. Pause and map each verb to filter, map, or reduce.",
                "Di: de esta lista, conserva estos elementos, transforma cada uno en aquello y combínalos en un resultado. Pausa y asigna cada verbo a filter, map o reduce.",
            ),
            notebook(
                "Do not mutate shared data",
                "No mutéis datos compartidos",
                "If two tasks read the same list, changing it in place creates timing bugs. Pause and name one value you should copy instead.",
                "Si dos tareas leen la misma lista, cambiarla en el lugar crea errores de tiempo. Pausa y nombra un valor que deberías copiar.",
            ),
            notebook(
                "Follow the pause",
                "Sigue la pausa",
                "await pauses the current async function, not the browser or the server. Continue when you can explain what other work can run during the wait.",
                "await pausa la función async actual, no el navegador ni el servidor. Continúa cuando puedas explicar qué otro trabajo puede ejecutarse durante la espera.",
            ),
        ],
        exercises=[
            exercise(
                "Given orders with amount and paid, write a pipeline that keeps unpaid orders, adds a 10% late fee, and sums the result.",
                "Dados pedidos con monto y pagado, escribe un pipeline que conserve los no pagados, añada un 10% de recargo y sume el resultado.",
                "filter first, then map, then reduce. Do not modify the original order objects.",
                "Primero filter, luego map y luego reduce. No modifiques los objetos de pedido originales.",
                "orders.filter(o => !o.paid).map(o => o.amount * 1.1).reduce((a, b) => a + b, 0).",
                "orders.filter(o => !o.paid).map(o => o.amount * 1.1).reduce((a, b) => a + b, 0).",
            ),
            exercise(
                "Explain why an async function returns before its body finishes, and what await does to the caller.",
                "Explica por qué una función async retorna antes de que termine su cuerpo y qué hace await con quien llama.",
                "The function returns a promise immediately. await suspends the async function until the promise settles.",
                "La función devuelve una promesa de inmediato. await suspende la función async hasta que la promesa se resuelve.",
                "It returns a promise; await pauses that function and lets the event loop run other tasks.",
                "Devuelve una promesa; await pausa esa función y deja que el bucle de eventos ejecute otras tareas.",
            ),
        ],
        quiz_data=quiz(
            "What does an async function return immediately?",
            "¿Qué devuelve inmediatamente una función async?",
            [("A promise", "Una promesa"), ("The final value", "El valor final"), ("Nothing, ever", "Nada, nunca")],
            0,
            "Correct. The promise represents the eventual value or error.",
            "Correcto. La promesa representa el valor o error eventual.",
            "Not quite. The final value is delivered later through the promise.",
            "No exactamente. El valor final llega después mediante la promesa.",
        ),
        mistakes_en=[
            "Mutating an array while another async task is reading it.",
            "Forgetting to catch a rejected promise.",
            "Assuming await blocks the entire program.",
        ],
        mistakes_es=[
            "Mutar un arreglo mientras otra tarea asíncrona lo lee.",
            "Olvidar capturar una promesa rechazada.",
            "Suponer que await bloquea todo el programa.",
        ],
        tips_en=[
            "Write one pure transformation per step.",
            "Copy before changing shared data.",
            "Add a timeout and an error path to every network call.",
        ],
        tips_es=[
            "Escribe una transformación pura por paso.",
            "Copia antes de cambiar datos compartidos.",
            "Añade un tiempo de espera y un camino de error a cada llamada de red.",
        ],
        review=[
            review_card(
                "What is a pure function?",
                "¿Qué es una función pura?",
                "A function whose output depends only on its inputs and that has no side effects.",
                "Una función cuya salida depende solo de sus entradas y no tiene efectos secundarios.",
            ),
            review_card(
                "What does await do?",
                "¿Qué hace await?",
                "It pauses the current async function until the promise settles.",
                "Pausa la función async actual hasta que la promesa se resuelve.",
            ),
        ],
    ),
]
