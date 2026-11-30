"""Fully authored Day 1 lessons for the seven-day bootcamp."""

from __future__ import annotations

from .lesson import concept, example, exercise, lesson, notebook, quiz, review_card

LESSONS = [
    lesson(
        slug="variables-types-operators",
        track_slug="bootcamp-day-1",
        day=1,
        position=0,
        minutes=30,
        title_en="Variables, types, and operators",
        title_es="Variables, tipos y operadores",
        summary_en="Give values a name, choose a type, and predict what an expression will do.",
        summary_es="Dale un nombre a los valores, elige un tipo y predice qué hará una expresión.",
        objectives_en=[
            "Explain a variable as a named reference to a value.",
            "Distinguish numbers, text, and booleans, including integer division.",
            "Predict the result of a small expression before running it.",
        ],
        objectives_es=[
            "Explicar una variable como una referencia con nombre a un valor.",
            "Distinguir números, texto y booleanos, incluida la división entera.",
            "Predecir el resultado de una expresión pequeña antes de ejecutarla.",
        ],
        explanation_en=(
            "A variable is a name attached to a value. The name lets you reuse and change that value "
            "without repeating it. A type describes what kind of value it is and which operations make "
            "sense: adding two numbers is different from joining two pieces of text, and a boolean can "
            "only be true or false. Some languages make you declare the type; Python infers it, while C "
            "requires an explicit type such as int or double.\n\n"
            "Operators combine values into expressions. Arithmetic operators follow precedence, so "
            "multiplication happens before addition. Integer division is the first place many beginners "
            "are surprised: in Python, 7 // 2 is 3 and 7 % 2 is 1, while 7 / 2 is 3.5. In C, dividing two "
            "ints also truncates toward zero. Before running code, write the value of each sub-expression "
            "on paper. That habit turns guessing into reasoning and prepares you for debugging."
        ),
        explanation_es=(
            "Una variable es un nombre asociado a un valor. El nombre te permite reutilizar y cambiar ese "
            "valor sin repetirlo. Un tipo describe qué clase de valor es y qué operaciones tienen sentido: "
            "sumar dos números es distinto de unir dos textos, y un booleano solo puede ser verdadero o "
            "falso. Algunos lenguajes exigen declarar el tipo; Python lo infiere, mientras que C requiere "
            "un tipo explícito como int o double.\n\n"
            "Los operadores combinan valores en expresiones. La aritmética respeta la precedencia, así que "
            "la multiplicación ocurre antes que la suma. La división entera sorprende a muchos principiantes: "
            "en Python, 7 // 2 es 3 y 7 % 2 es 1, mientras que 7 / 2 es 3.5. En C, dividir dos enteros también "
            "trunca hacia cero. Antes de ejecutar código, escribe el valor de cada subexpresión en papel. Ese "
            "hábito convierte las conjeturas en razonamiento y te prepara para depurar."
        ),
        concepts=[
            concept(
                "Variable",
                "Variable",
                "A name bound to a value. Reassignment changes the binding, not the old value stored elsewhere.",
                "Un nombre ligado a un valor. La reasignación cambia la ligadura, no el valor antiguo guardado en otro lugar.",
            ),
            concept(
                "Type",
                "Tipo",
                "A category that defines valid values and operations: int, float, str, bool, and so on.",
                "Una categoría que define valores y operaciones válidos: int, float, str, bool, etc.",
            ),
            concept(
                "Expression",
                "Expresión",
                "A combination of values, variables, and operators that produces a new value.",
                "Una combinación de valores, variables y operadores que produce un valor nuevo.",
            ),
            concept(
                "Integer division",
                "División entera",
                "// keeps the whole part and % keeps the remainder; both are exact tools for grouping.",
                "// conserva la parte entera y % conserva el resto; ambas son herramientas exactas para agrupar.",
            ),
        ],
        examples=[
            example(
                "Track a temperature",
                "Registrar una temperatura",
                "python",
                "celsius = 21\nfahrenheit = celsius * 9 / 5 + 32\nprint(fahrenheit)  # 69.8",
                "The expression is evaluated from the inside out: multiply, divide, then add. The variable stores the result, not the formula.",
                "La expresión se evalúa de dentro hacia fuera: multiplicar, dividir y sumar. La variable guarda el resultado, no la fórmula.",
            ),
            example(
                "Integer division in C",
                "División entera en C",
                "c",
                "#include <stdio.h>\n\nint main(void)\n{\n    int total = 7;\n    int people = 2;\n    printf(\"%d items each, %d left\\n\", total / people, total % people);\n    return 0;\n}",
                "Both operands are ints, so / truncates. Mixing in a double, such as 7.0 / 2, would keep the fraction.",
                "Ambos operandos son int, así que / trunca. Usar un double, como 7.0 / 2, conservaría la fracción.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Say it plainly",
                "Dilo con claridad",
                "A variable is a name for a value. A type says what operations are allowed. Pause here and explain the difference in your own words.",
                "Una variable es un nombre para un valor. Un tipo dice qué operaciones están permitidas. Pausa aquí y explica la diferencia con tus palabras.",
            ),
            notebook(
                "Trace the expression",
                "Traza la expresión",
                "For 7 // 2, ask: how many whole groups of two fit into seven? The answer is three, with one left over. Continue when you can state both results.",
                "Para 7 // 2, pregunta: ¿cuántos grupos completos de dos caben en siete? La respuesta es tres, con uno de resto. Continúa cuando puedas decir ambos resultados.",
            ),
            notebook(
                "Connect to a real task",
                "Conéctalo con una tarea real",
                "A shopping cart stores a quantity, a price, and a total. Name each value and its type, then pause before reading the next section.",
                "Un carrito de compras guarda una cantidad, un precio y un total. Nombra cada valor y su tipo, luego pausa antes de leer la siguiente sección.",
            ),
        ],
        exercises=[
            exercise(
                "A program has 17 cookies and 5 children. Write the expression for whole cookies per child and the expression for leftovers. Then state both values.",
                "Un programa tiene 17 galletas y 5 niños. Escribe la expresión para las galletas enteras por niño y la expresión para las sobrantes. Luego indica ambos valores.",
                "Use // for whole groups and % for the remainder. Check that groups times children plus leftovers equals 17.",
                "Usa // para grupos enteros y % para el resto. Comprueba que grupos por niños más sobrantes sea 17.",
                "17 // 5 = 3 and 17 % 5 = 2, because 3 * 5 + 2 = 17.",
                "17 // 5 = 3 y 17 % 5 = 2, porque 3 * 5 + 2 = 17.",
            ),
            exercise(
                "Predict the output of: price = 12; quantity = 3; discount = 5; total = price * quantity - discount. Explain the order of operations.",
                "Predice la salida de: price = 12; quantity = 3; discount = 5; total = price * quantity - discount. Explica el orden de las operaciones.",
                "Multiplication binds more tightly than subtraction. Compute 12 * 3 first.",
                "La multiplicación se agrupa más fuerte que la resta. Calcula primero 12 * 3.",
                "total is 31; the multiplication happens first, then 5 is subtracted.",
                "total es 31; la multiplicación ocurre primero y luego se resta 5.",
            ),
        ],
        quiz_data=quiz(
            "In Python, what is the value of 7 // 2?",
            "En Python, ¿cuál es el valor de 7 // 2?",
            [("3", "3"), ("3.5", "3.5"), ("1", "1")],
            0,
            "Correct. // keeps the whole part, so 7 // 2 is 3. The remainder is available with 7 % 2.",
            "Correcto. // conserva la parte entera, así que 7 // 2 es 3. El resto se obtiene con 7 % 2.",
            "Not quite. // is integer division; it does not keep the decimal fraction.",
            "No exactamente. // es división entera; no conserva la fracción decimal.",
        ),
        mistakes_en=[
            "Confusing / with // and expecting a fraction from integer division.",
            "Using a variable before giving it a value or before declaring it.",
            "Assuming text and numbers can be added without converting one side.",
        ],
        mistakes_es=[
            "Confundir / con // y esperar una fracción de la división entera.",
            "Usar una variable antes de darle un valor o declararla.",
            "Suponer que texto y números se pueden sumar sin convertir un lado.",
        ],
        tips_en=[
            "Write the type next to every new variable in your notes for the first week.",
            "Trace one expression by hand before trusting the output.",
            "Name variables after meaning, not after type: total_price beats number2.",
        ],
        tips_es=[
            "Escribe el tipo junto a cada variable nueva durante la primera semana.",
            "Traza una expresión a mano antes de confiar en la salida.",
            "Nombra las variables por su significado, no por su tipo: precio_total supera a numero2.",
        ],
        review=[
            review_card(
                "What is the difference between / and // in Python?",
                "¿Cuál es la diferencia entre / y // en Python?",
                "/ returns a floating-point result; // returns the whole part of the division.",
                "/ devuelve un resultado decimal; // devuelve la parte entera de la división.",
            ),
            review_card(
                "Why does a type matter?",
                "¿Por qué importa un tipo?",
                "It defines which values are valid and which operations behave predictably.",
                "Define qué valores son válidos y qué operaciones se comportan de forma predecible.",
            ),
        ],
    ),
    lesson(
        slug="logical-thinking-pseudocode-flowcharts",
        track_slug="bootcamp-day-1",
        day=1,
        position=1,
        minutes=35,
        title_en="Logical thinking, pseudocode, and flowcharts",
        title_es="Pensamiento lógico, pseudocódigo y diagramas de flujo",
        summary_en="Turn a fuzzy task into inputs, steps, decisions, and a testable result.",
        summary_es="Convierte una tarea difusa en entradas, pasos, decisiones y un resultado comprobable.",
        objectives_en=[
            "Break a problem into input, process, output, and edge cases.",
            "Write pseudocode that a classmate could follow without guessing.",
            "Represent decisions and repetition with a simple flowchart.",
        ],
        objectives_es=[
            "Dividir un problema en entrada, proceso, salida y casos límite.",
            "Escribir pseudocódigo que otra persona pueda seguir sin adivinar.",
            "Representar decisiones y repetición con un diagrama de flujo simple.",
        ],
        explanation_en=(
            "Programming starts before syntax. Logical thinking means asking what goes in, what must happen, "
            "what comes out, and what could go wrong. Write those four parts in plain language. Then list the "
            "edge cases: zero items, an empty name, a negative price, or a value that is exactly on a boundary. "
            "If you cannot describe a case, you are not ready to code it.\n\n"
            "Pseudocode is structured English (or Spanish) with indentation. It names the steps without "
            "worrying about semicolons. A flowchart adds shapes: an oval for start or end, a rectangle for a "
            "process, a diamond for a decision, and arrows for flow. The goal is not decoration. A good diagram "
            "or pseudocode exposes a missing branch or a repeated step before a single line of code exists. "
            "Use the same discipline for a login form, a game loop, or a data import."
        ),
        explanation_es=(
            "La programación empieza antes de la sintaxis. Pensar lógicamente significa preguntar qué entra, "
            "qué debe ocurrir, qué sale y qué podría fallar. Escribe esas cuatro partes en lenguaje sencillo. "
            "Luego enumera los casos límite: cero elementos, un nombre vacío, un precio negativo o un valor "
            "exactamente en el límite. Si no puedes describir un caso, aún no estás listo para programarlo.\n\n"
            "El pseudocódigo es lenguaje estructurado con sangría. Nombra los pasos sin preocuparte por los "
            "puntos y comas. Un diagrama de flujo añade formas: un óvalo para inicio o fin, un rectángulo para "
            "un proceso, un rombo para una decisión y flechas para el flujo. El objetivo no es decorar. Un buen "
            "diagrama o pseudocódigo revela una rama faltante o un paso repetido antes de escribir código. Usa "
            "la misma disciplina para un formulario de acceso, un bucle de juego o una importación de datos."
        ),
        concepts=[
            concept(
                "Decomposition",
                "Descomposición",
                "Split a large task into smaller steps that can be explained and checked independently.",
                "Divide una tarea grande en pasos pequeños que se puedan explicar y comprobar por separado.",
            ),
            concept(
                "Edge case",
                "Caso límite",
                "An input at the boundary: empty, zero, negative, maximum, or duplicated.",
                "Una entrada en el límite: vacía, cero, negativa, máxima o duplicada.",
            ),
            concept(
                "Decision",
                "Decisión",
                "A question with two or more paths. Every path must eventually reach an end.",
                "Una pregunta con dos o más caminos. Todo camino debe llegar a un final.",
            ),
            concept(
                "Loop",
                "Bucle",
                "A step that repeats while a condition holds; it needs a clear stopping rule.",
                "Un paso que se repite mientras se cumple una condición; necesita una regla clara para detenerse.",
            ),
        ],
        examples=[
            example(
                "Pseudocode for an average",
                "Pseudocódigo para un promedio",
                "text",
                "START\n  total <- 0\n  count <- 0\n  FOR each score IN scores\n    total <- total + score\n    count <- count + 1\n  END FOR\n  IF count = 0 THEN\n    RETURN \"no scores\"\n  ELSE\n    RETURN total / count\n  END IF\nEND",
                "The empty-list branch is explicit. Without it, the program would divide by zero.",
                "La rama de lista vacía es explícita. Sin ella, el programa dividiría entre cero.",
            ),
            example(
                "Flowchart for a discount",
                "Diagrama de flujo para un descuento",
                "text",
                "START -> read price -> price >= 100? --yes--> price = price * 0.9 -> show price\n                                      |\n                                      no\n                                      |\n                                  show price -> END",
                "The diamond is the decision. Both arrows continue to an output, so the chart has no dead end.",
                "El rombo es la decisión. Ambas flechas continúan hacia una salida, así que el diagrama no tiene callejones sin salida.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the contract",
                "Nombra el contrato",
                "Before code, say: given these inputs, produce this output, and handle these edge cases. Pause and write one contract for a password checker.",
                "Antes del código, di: dadas estas entradas, produce esta salida y maneja estos casos límite. Pausa y escribe un contrato para un verificador de contraseñas.",
            ),
            notebook(
                "Walk the paths",
                "Recorre los caminos",
                "Trace every branch of a decision with a concrete value. If a branch has no exit, the design is incomplete. Continue when each path reaches an end.",
                "Recorre cada rama de una decisión con un valor concreto. Si una rama no tiene salida, el diseño está incompleto. Continúa cuando cada camino llegue a un final.",
            ),
            notebook(
                "Keep it readable",
                "Mantén la legibilidad",
                "Pseudocode is for humans first. Use one action per line and indent the steps inside a decision or loop. Pause before translating it into a language.",
                "El pseudocódigo es para humanos primero. Usa una acción por línea y sangra los pasos dentro de una decisión o bucle. Pausa antes de traducirlo a un lenguaje.",
            ),
        ],
        exercises=[
            exercise(
                "Write pseudocode for a login: read email and password, reject empty values, compare with stored values, and return success or failure.",
                "Escribe pseudocódigo para un inicio de sesión: leer correo y contraseña, rechazar valores vacíos, comparar con los valores guardados y devolver éxito o fallo.",
                "Start with the two empty checks. Then one decision for a match. Make every branch return a result.",
                "Empieza con las dos comprobaciones de vacío. Luego una decisión para la coincidencia. Haz que cada rama devuelva un resultado.",
                "READ email, password; IF either is empty RETURN error; IF pair matches stored pair RETURN success; ELSE RETURN failure.",
                "LEER correo, contraseña; SI alguno está vacío DEVOLVER error; SI el par coincide con el guardado DEVOLVER éxito; SI NO DEVOLVER fallo.",
            ),
            exercise(
                "Draw a flowchart for a traffic light that cycles green, yellow, red, then green. Identify the stopping condition.",
                "Dibuja un diagrama de flujo para un semáforo que cicla verde, amarillo, rojo y verde. Identifica la condición de parada.",
                "A cycle has no natural end. Add a manual stop or a count so the diagram is finite.",
                "Un ciclo no tiene final natural. Añade una parada manual o un contador para que el diagrama sea finito.",
                "Three process states connected in a cycle, plus a stop condition such as 'power off' or 'after N cycles'.",
                "Tres estados de proceso conectados en ciclo, más una condición como 'apagar' o 'después de N ciclos'.",
            ),
        ],
        quiz_data=quiz(
            "What is the best first step when designing an algorithm?",
            "¿Cuál es el mejor primer paso al diseñar un algoritmo?",
            [
                ("Define inputs, outputs, and edge cases", "Definir entradas, salidas y casos límite"),
                ("Choose a programming language", "Elegir un lenguaje de programación"),
                ("Optimize the loop", "Optimizar el bucle"),
            ],
            0,
            "Correct. A clear contract and edge cases guide every later decision.",
            "Correcto. Un contrato claro y los casos límite guían cada decisión posterior.",
            "Not yet. Language and optimization come after the problem is understood.",
            "Todavía no. El lenguaje y la optimización vienen después de comprender el problema.",
        ),
        mistakes_en=[
            "Writing code first and discovering the missing cases later.",
            "Drawing a decision with only one outgoing arrow.",
            "Using a loop without a stopping condition or counter.",
        ],
        mistakes_es=[
            "Escribir código primero y descubrir los casos faltantes después.",
            "Dibujar una decisión con una sola flecha de salida.",
            "Usar un bucle sin condición de parada ni contador.",
        ],
        tips_en=[
            "Use a table with columns for input, expected output, and notes.",
            "Explain the algorithm aloud; gaps become obvious.",
            "Keep pseudocode at one level of detail until it is correct.",
        ],
        tips_es=[
            "Usa una tabla con columnas para entrada, salida esperada y notas.",
            "Explica el algoritmo en voz alta; las lagunas se vuelven obvias.",
            "Mantén el pseudocódigo en un solo nivel de detalle hasta que sea correcto.",
        ],
        review=[
            review_card(
                "What four questions frame a problem?",
                "¿Qué cuatro preguntas enmarcan un problema?",
                "What goes in, what must happen, what comes out, and what could go wrong.",
                "Qué entra, qué debe ocurrir, qué sale y qué podría fallar.",
            ),
            review_card(
                "Why add an empty-input case?",
                "¿Por qué añadir un caso de entrada vacía?",
                "It prevents division by zero, missing data, and misleading success messages.",
                "Evita división entre cero, datos faltantes y mensajes de éxito engañosos.",
            ),
        ],
    ),
    lesson(
        slug="first-programs-c-python",
        track_slug="bootcamp-day-1",
        day=1,
        position=2,
        minutes=40,
        title_en="Your first C and Python programs",
        title_es="Tus primeros programas en C y Python",
        summary_en="Read, compile, run, and modify a tiny program in two different languages.",
        summary_es="Lee, compila, ejecuta y modifica un programa pequeño en dos lenguajes distintos.",
        objectives_en=[
            "Identify the entry point and output statement in C and Python.",
            "Explain compiled versus interpreted execution at a high level.",
            "Modify a program and predict the new output before running it.",
        ],
        objectives_es=[
            "Identificar el punto de entrada y la salida en C y Python.",
            "Explicar a grandes rasgos la ejecución compilada frente a la interpretada.",
            "Modificar un programa y predecir la nueva salida antes de ejecutarlo.",
        ],
        explanation_en=(
            "A program is a sequence of instructions stored in a text file. C is usually compiled: a compiler "
            "translates the whole file into machine code, and you run the resulting executable. Python is "
            "usually interpreted: the interpreter reads and executes the file. The practical difference is the "
            "feedback loop. C catches many type errors before the program runs but asks you to declare types "
            "and compile. Python is quicker to edit but can fail later on a value you did not expect.\n\n"
            "Both languages still need the same three ideas: a starting point, a way to store values, and a way "
            "to produce output. In C, main is the entry point, printf prints, and every statement ends with a "
            "semicolon. In Python, execution starts at the top of the file and print is a function. Do not "
            "memorize the ceremony. Read the program line by line, say what each line changes, and predict the "
            "output before you run it."
        ),
        explanation_es=(
            "Un programa es una secuencia de instrucciones guardada en un archivo de texto. C suele compilarse: "
            "un compilador traduce todo el archivo a código máquina y ejecutas el resultado. Python suele "
            "interpretarse: el intérprete lee y ejecuta el archivo. La diferencia práctica está en el ciclo de "
            "retroalimentación. C detecta muchos errores de tipo antes de ejecutar, pero exige declarar tipos y "
            "compilar. Python se edita más rápido, pero puede fallar después con un valor inesperado.\n\n"
            "Ambos lenguajes necesitan las mismas tres ideas: un punto de inicio, una forma de guardar valores y "
            "una forma de producir salida. En C, main es el punto de entrada, printf imprime y cada instrucción "
            "termina con punto y coma. En Python, la ejecución empieza al inicio del archivo y print es una "
            "función. No memorices la ceremonia. Lee el programa línea por línea, di qué cambia cada línea y "
            "predice la salida antes de ejecutarlo."
        ),
        concepts=[
            concept(
                "Entry point",
                "Punto de entrada",
                "The place where execution begins: main in C, the top of the file in a Python script.",
                "El lugar donde empieza la ejecución: main en C, el inicio del archivo en un script de Python.",
            ),
            concept(
                "Compilation",
                "Compilación",
                "Translation from source code to an executable before the program runs.",
                "Traducción del código fuente a un ejecutable antes de que el programa se ejecute.",
            ),
            concept(
                "Statement",
                "Instrucción",
                "One complete action, such as assigning a value or printing a result.",
                "Una acción completa, como asignar un valor o imprimir un resultado.",
            ),
            concept(
                "Output",
                "Salida",
                "The visible result of a program: text, a number, a file, or an error message.",
                "El resultado visible de un programa: texto, un número, un archivo o un mensaje de error.",
            ),
        ],
        examples=[
            example(
                "Hello and sum in C",
                "Hola y suma en C",
                "c",
                "#include <stdio.h>\n\nint main(void)\n{\n    int a = 4;\n    int b = 6;\n    printf(\"Hello, Academy!\\n\");\n    printf(\"Sum: %d\\n\", a + b);\n    return 0;\n}",
                "Compile with cc hello.c -o hello, then run ./hello. The %d placeholder is replaced by a + b.",
                "Compila con cc hello.c -o hello y ejecuta ./hello. El marcador %d se reemplaza por a + b.",
            ),
            example(
                "Hello and sum in Python",
                "Hola y suma en Python",
                "python",
                "a = 4\nb = 6\nprint(\"Hello, Academy!\")\nprint(f\"Sum: {a + b}\")",
                "Save as hello.py and run python hello.py. The f-string inserts the expression into the text.",
                "Guarda como hello.py y ejecuta python hello.py. La f-string inserta la expresión en el texto.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Read the skeleton",
                "Lee el esqueleto",
                "C needs a header, a main function, braces, and a return. Python needs none of that ceremony. Pause and name the entry point in each language.",
                "C necesita una cabecera, una función main, llaves y un return. Python no necesita esa ceremonia. Pausa y nombra el punto de entrada en cada lenguaje.",
            ),
            notebook(
                "Predict before running",
                "Predice antes de ejecutar",
                "If a is four and b is six, the sum is ten. Say the output aloud before you run either program. Continue when your prediction matches the code.",
                "Si a es cuatro y b es seis, la suma es diez. Di la salida en voz alta antes de ejecutar cualquiera de los dos programas. Continúa cuando tu predicción coincida con el código.",
            ),
            notebook(
                "Change one thing",
                "Cambia una cosa",
                "Change b to ten and predict the new sum. One controlled change teaches more than copying a large program. Pause before the exercises.",
                "Cambia b a diez y predice la nueva suma. Un cambio controlado enseña más que copiar un programa grande. Pausa antes de los ejercicios.",
            ),
        ],
        exercises=[
            exercise(
                "Modify the Python example to print the product instead of the sum. Predict the result for a = 4 and b = 6.",
                "Modifica el ejemplo de Python para imprimir el producto en lugar de la suma. Predice el resultado para a = 4 y b = 6.",
                "The operator for multiplication is *. Keep the f-string and change only the expression.",
                "El operador de multiplicación es *. Conserva la f-string y cambia solo la expresión.",
                "print(f\"Product: {a * b}\") prints Product: 24.",
                "print(f\"Product: {a * b}\") imprime Product: 24.",
            ),
            exercise(
                "Write the C program that prints your name and the number of minutes you studied today. Use one int variable.",
                "Escribe el programa en C que imprima tu nombre y los minutos que estudiaste hoy. Usa una variable int.",
                "Declare int minutes = 30; then use printf with %d for the number.",
                "Declara int minutes = 30; luego usa printf con %d para el número.",
                "A main function, one int declaration, one printf with text and %d, and return 0.",
                "Una función main, una declaración int, un printf con texto y %d, y return 0.",
            ),
        ],
        quiz_data=quiz(
            "Which statement about C and Python is accurate?",
            "¿Qué afirmación sobre C y Python es correcta?",
            [
                ("C is usually compiled; Python is usually interpreted", "C suele compilarse; Python suele interpretarse"),
                ("C cannot store numbers", "C no puede guardar números"),
                ("Python requires a main function", "Python requiere una función main"),
            ],
            0,
            "Correct. Compilation and interpretation describe the usual execution model, not a rule about what is possible.",
            "Correcto. Compilación e interpretación describen el modelo habitual de ejecución, no una regla sobre lo posible.",
            "Not quite. C stores numbers, and a Python script does not need main.",
            "No exactamente. C guarda números y un script de Python no necesita main.",
        ),
        mistakes_en=[
            "Forgetting the semicolon or the return statement in C.",
            "Running a C source file directly instead of compiling it first.",
            "Assuming Python's indentation is optional; it defines blocks.",
        ],
        mistakes_es=[
            "Olvidar el punto y coma o el return en C.",
            "Ejecutar un archivo fuente de C directamente en lugar de compilarlo.",
            "Suponer que la sangría de Python es opcional; define bloques.",
        ],
        tips_en=[
            "Compile and run immediately after a tiny edit so errors stay local.",
            "Read compiler errors from the first line, not the last.",
            "Keep one working program and evolve it instead of starting over.",
        ],
        tips_es=[
            "Compila y ejecuta inmediatamente tras un cambio pequeño para localizar errores.",
            "Lee los errores del compilador desde la primera línea, no la última.",
            "Conserva un programa que funcione y hazlo evolucionar en lugar de empezar de nuevo.",
        ],
        review=[
            review_card(
                "What does a compiler do?",
                "¿Qué hace un compilador?",
                "It translates source code into an executable before the program runs.",
                "Traduce el código fuente a un ejecutable antes de que el programa se ejecute.",
            ),
            review_card(
                "Where does execution start in each language?",
                "¿Dónde empieza la ejecución en cada lenguaje?",
                "In C, at main; in a Python script, at the first statement.",
                "En C, en main; en un script de Python, en la primera instrucción.",
            ),
        ],
    ),
    lesson(
        slug="day-1-practice-lab",
        track_slug="bootcamp-day-1",
        day=1,
        position=3,
        minutes=30,
        title_en="Day 1 practice lab: trace, test, and explain",
        title_es="Laboratorio del día 1: traza, prueba y explica",
        summary_en="Use a trace table and small tests to prove that a program does what you intended.",
        summary_es="Usa una tabla de traza y pruebas pequeñas para demostrar que un programa hace lo que pretendías.",
        objectives_en=[
            "Trace variable values line by line without running code.",
            "Choose a normal case, an edge case, and a failure case.",
            "Explain a bug in plain language before fixing it.",
        ],
        objectives_es=[
            "Trazar los valores de las variables línea por línea sin ejecutar código.",
            "Elegir un caso normal, un caso límite y un caso de fallo.",
            "Explicar un error en lenguaje sencillo antes de corregirlo.",
        ],
        explanation_en=(
            "Deliberate practice is not repeating a tutorial. It is making a prediction, checking it, and "
            "explaining the difference. A trace table has one row per step and one column per variable. Fill it "
            "in by hand: what is the value now, and why did it change? When the table disagrees with the program, "
            "you have found either a bug or a misunderstanding. Both are useful.\n\n"
            "Testing starts with a small set of cases that represent different risks: a normal case, a boundary "
            "case such as zero, and an invalid case such as empty text. You do not need a framework on day one. "
            "Write the input, the expected output, and the reason in a table. Then compare. This is also the "
            "moment to practice the rubber-duck explanation: say what the code should do, line by line, out "
            "loud. Vague language usually hides a vague design."
        ),
        explanation_es=(
            "La práctica deliberada no es repetir un tutorial. Es hacer una predicción, comprobarla y explicar "
            "la diferencia. Una tabla de traza tiene una fila por paso y una columna por variable. Complétala a "
            "mano: ¿cuál es el valor ahora y por qué cambió? Cuando la tabla no coincide con el programa, has "
            "encontrado un error o una comprensión equivocada. Ambos son útiles.\n\n"
            "Las pruebas empiezan con un conjunto pequeño de casos que representan riesgos distintos: un caso "
            "normal, un caso límite como cero y un caso inválido como texto vacío. No necesitas un framework el "
            "primer día. Escribe la entrada, la salida esperada y la razón en una tabla. Luego compara. Este es "
            "también el momento de practicar la explicación del patito de goma: di qué debería hacer el código, "
            "línea por línea, en voz alta. El lenguaje vago suele ocultar un diseño vago."
        ),
        concepts=[
            concept(
                "Trace table",
                "Tabla de traza",
                "A manual record of each variable after each step; it exposes hidden assumptions.",
                "Un registro manual de cada variable tras cada paso; expone suposiciones ocultas.",
            ),
            concept(
                "Test case",
                "Caso de prueba",
                "An input, an expected output, and a reason for choosing that input.",
                "Una entrada, una salida esperada y una razón para elegir esa entrada.",
            ),
            concept(
                "Boundary",
                "Límite",
                "A value at the edge of valid input, such as zero, one, or the maximum.",
                "Un valor en el borde de la entrada válida, como cero, uno o el máximo.",
            ),
            concept(
                "Rubber duck",
                "Patito de goma",
                "Explaining code aloud to another person or object to reveal gaps in reasoning.",
                "Explicar el código en voz alta a otra persona u objeto para revelar lagunas de razonamiento.",
            ),
        ],
        examples=[
            example(
                "A five-line trace",
                "Una traza de cinco líneas",
                "python",
                "price = 12\nquantity = 3\ndiscount = 5\ntotal = price * quantity - discount\nprint(total)",
                "Trace: price 12, quantity 3, discount 5, total 31. The table proves the multiplication happened before subtraction.",
                "Traza: price 12, quantity 3, discount 5, total 31. La tabla demuestra que la multiplicación ocurrió antes de la resta.",
            ),
            example(
                "A boundary test",
                "Una prueba de límite",
                "text",
                "Case: quantity = 0\nExpected total: 0 - discount\nQuestion: should a discount apply to an empty cart?\nDecision: add an explicit empty-cart branch.",
                "The test is valuable because it forces a product decision, not just a code change.",
                "La prueba es valiosa porque obliga a tomar una decisión de producto, no solo a cambiar código.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Predict first",
                "Predice primero",
                "Cover the output and write your prediction. Then uncover it. A wrong prediction is the most useful part of practice. Pause and write one prediction now.",
                "Tapa la salida y escribe tu predicción. Luego destápala. Una predicción equivocada es la parte más útil de la práctica. Pausa y escribe una predicción ahora.",
            ),
            notebook(
                "Choose three tests",
                "Elige tres pruebas",
                "Pick a normal value, a boundary value, and an invalid value. Say why each one matters. Continue when you can justify all three.",
                "Elige un valor normal, un valor límite y un valor inválido. Di por qué importa cada uno. Continúa cuando puedas justificar los tres.",
            ),
            notebook(
                "Explain the bug",
                "Explica el error",
                "Describe the bug as: when this input happens, this line produces this wrong value, because this assumption is false. Pause before fixing anything.",
                "Describe el error así: cuando ocurre esta entrada, esta línea produce este valor incorrecto, porque esta suposición es falsa. Pausa antes de corregir nada.",
            ),
        ],
        exercises=[
            exercise(
                "Trace this program by hand: x = 5; y = 2; x = x + y; y = x * 2; print(x, y). Build a table with one row per statement.",
                "Traza este programa a mano: x = 5; y = 2; x = x + y; y = x * 2; print(x, y). Crea una tabla con una fila por instrucción.",
                "Update a variable only when its line runs. The new x is used by the next line.",
                "Actualiza una variable solo cuando se ejecuta su línea. La nueva x se usa en la línea siguiente.",
                "After line 3, x is 7. After line 4, y is 14. Output: 7 14.",
                "Tras la línea 3, x es 7. Tras la línea 4, y es 14. Salida: 7 14.",
            ),
            exercise(
                "A program calculates a 10% discount for every order. List one normal case, one boundary case, and one invalid case, with expected behavior.",
                "Un programa calcula un 10% de descuento para cada pedido. Enumera un caso normal, uno límite y uno inválido, con el comportamiento esperado.",
                "Consider price zero and negative price. Decide whether the discount should apply before writing code.",
                "Considera precio cero y precio negativo. Decide si el descuento debe aplicarse antes de escribir código.",
                "Normal: 100 -> 90. Boundary: 0 -> 0 with no error. Invalid: -5 -> reject with a clear message.",
                "Normal: 100 -> 90. Límite: 0 -> 0 sin error. Inválido: -5 -> rechazar con un mensaje claro.",
            ),
        ],
        quiz_data=quiz(
            "Which test case is most likely to reveal a hidden assumption?",
            "¿Qué caso de prueba es más probable que revele una suposición oculta?",
            [
                ("An empty or zero input", "Una entrada vacía o cero"),
                ("The same normal input repeated", "La misma entrada normal repetida"),
                ("A larger version of the normal input", "Una versión más grande de la entrada normal"),
            ],
            0,
            "Correct. Empty and zero inputs often expose missing branches and division by zero.",
            "Correcto. Las entradas vacías y cero suelen exponer ramas faltantes y división entre cero.",
            "Not quite. Repeating a normal input rarely tests a new path.",
            "No exactamente. Repetir una entrada normal rara vez prueba un camino nuevo.",
        ),
        mistakes_en=[
            "Running code before writing down the expected result.",
            "Testing only the happy path and calling it complete.",
            "Changing several lines at once, then losing track of which change fixed the bug.",
        ],
        mistakes_es=[
            "Ejecutar código antes de escribir el resultado esperado.",
            "Probar solo el camino feliz y considerarlo completo.",
            "Cambiar varias líneas a la vez y perder de vista qué cambio corrigió el error.",
        ],
        tips_en=[
            "Keep a trace table next to the editor for the first month.",
            "Write the reason for each test case, not just the value.",
            "Fix one hypothesis at a time and re-run the same test.",
        ],
        tips_es=[
            "Mantén una tabla de traza junto al editor durante el primer mes.",
            "Escribe la razón de cada caso de prueba, no solo el valor.",
            "Corrige una hipótesis a la vez y vuelve a ejecutar la misma prueba.",
        ],
        review=[
            review_card(
                "What belongs in a test case?",
                "¿Qué incluye un caso de prueba?",
                "Input, expected output, and the reason the case is worth testing.",
                "Entrada, salida esperada y la razón por la que vale la pena probarlo.",
            ),
            review_card(
                "Why trace by hand?",
                "¿Por qué trazar a mano?",
                "It reveals your assumptions and lets you compare them with the actual execution.",
                "Revela tus suposiciones y te permite compararlas con la ejecución real.",
            ),
        ],
    ),
]
