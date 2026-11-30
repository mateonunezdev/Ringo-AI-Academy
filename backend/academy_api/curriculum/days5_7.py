"""Bootcamp lessons for days 5 through 7."""

from __future__ import annotations

from .lesson import concept, example, exercise, lesson, notebook, quiz, review_card

LESSONS = [
    lesson(
        slug="databases-joins-indexes-transactions",
        track_slug="bootcamp-day-5",
        day=5,
        position=0,
        minutes=40,
        title_en="Databases: joins, indexes, and transactions",
        title_es="Bases de datos: joins, índices y transacciones",
        summary_en="Model related facts, combine them safely, and keep changes atomic.",
        summary_es="Modela hechos relacionados, combínalos con seguridad y mantén los cambios atómicos.",
        objectives_en=[
            "Design tables with primary and foreign keys.",
            "Use joins to combine rows without duplicating data.",
            "Explain what an index speeds up and what a transaction protects.",
        ],
        objectives_es=[
            "Diseñar tablas con claves primarias y foráneas.",
            "Usar joins para combinar filas sin duplicar datos.",
            "Explicar qué acelera un índice y qué protege una transacción.",
        ],
        explanation_en=(
            "A relational database stores facts in tables. A primary key uniquely identifies a row; a foreign "
            "key points to a row in another table. Instead of repeating a customer's address in every order, "
            "store the customer once and reference the id. A join combines the tables at query time. An inner "
            "join keeps only matching pairs; a left join keeps every row from the left side and fills missing "
            "matches with NULL.\n\n"
            "An index is a separate structure that speeds up lookups and joins on specific columns, at the cost "
            "of storage and slower writes. A transaction groups several changes so they either all commit or all "
            "roll back. That is essential for transfers, inventory, and anything where a half-finished change "
            "would corrupt the meaning of the data. Normalize to remove duplication, then denormalize only with "
            "a measured reason. NoSQL is not one thing: document, key-value, wide-column, and graph stores "
            "trade joins and strict schemas for different access patterns. Choose the model that matches the "
            "queries and consistency you actually need."
        ),
        explanation_es=(
            "Una base de datos relacional guarda hechos en tablas. Una clave primaria identifica una fila de "
            "forma única; una clave foránea apunta a una fila de otra tabla. En lugar de repetir la dirección de "
            "un cliente en cada pedido, guarda el cliente una vez y referencia su id. Un join combina las tablas "
            "al consultar. Un inner join conserva solo los pares que coinciden; un left join conserva todas las "
            "filas de la izquierda y rellena las ausencias con NULL.\n\n"
            "Un índice es una estructura aparte que acelera búsquedas y joins sobre columnas concretas, a cambio "
            "de almacenamiento y escrituras más lentas. Una transacción agrupa varios cambios para que todos se "
            "confirmen o todos se reviertan. Es esencial para transferencias, inventario y cualquier caso donde "
            "un cambio a medias corrompa el significado. Normaliza para quitar duplicación y desnormaliza solo "
            "con una razón medida. NoSQL no es una sola cosa: los almacenes de documentos, clave-valor, columnas "
            "anchas y grafos cambian joins y esquemas estrictos por otros patrones de acceso. Elige el modelo "
            "que coincida con las consultas y la consistencia que realmente necesitas."
        ),
        concepts=[
            concept(
                "Primary key",
                "Clave primaria",
                "A column or set of columns that uniquely identifies each row.",
                "Una columna o conjunto que identifica de forma única cada fila.",
            ),
            concept(
                "Foreign key",
                "Clave foránea",
                "A reference from one table to a row in another table.",
                "Una referencia de una tabla a una fila de otra tabla.",
            ),
            concept(
                "Index",
                "Índice",
                "A lookup structure that speeds reads on chosen columns but costs space and writes.",
                "Una estructura de búsqueda que acelera lecturas en columnas elegidas pero cuesta espacio y escrituras.",
            ),
            concept(
                "Transaction",
                "Transacción",
                "A group of operations that commit together or roll back together.",
                "Un grupo de operaciones que se confirman o revierten juntas.",
            ),
            concept(
                "NoSQL trade-offs",
                "Compromisos NoSQL",
                "Document, key-value, wide-column, and graph stores optimize different access patterns; they are not a single model.",
                "Los almacenes de documentos, clave-valor, columnas anchas y grafos optimizan patrones distintos; no son un solo modelo.",
            ),
        ],
        examples=[
            example(
                "Join orders to customers",
                "Unir pedidos con clientes",
                "sql",
                "SELECT o.id, c.name, o.total\nFROM orders AS o\nJOIN customers AS c ON c.id = o.customer_id\nWHERE o.created_at >= '2026-01-01'\nORDER BY o.created_at DESC;",
                "The join uses the foreign key. Selecting c.name avoids copying the name into every order row.",
                "El join usa la clave foránea. Seleccionar c.name evita copiar el nombre en cada pedido.",
            ),
            example(
                "A safe transfer",
                "Una transferencia segura",
                "sql",
                "BEGIN TRANSACTION;\nUPDATE accounts SET balance = balance - 50 WHERE id = 1;\nUPDATE accounts SET balance = balance + 50 WHERE id = 2;\nCOMMIT;",
                "If the second update fails, rollback prevents money from disappearing.",
                "Si la segunda actualización falla, rollback evita que el dinero desaparezca.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Find the duplicate",
                "Encuentra el duplicado",
                "If the same customer name and address repeat in many rows, the fact belongs in a customers table. Pause and name the key that connects them.",
                "Si el mismo nombre y dirección se repiten en muchas filas, el hecho pertenece a una tabla customers. Pausa y nombra la clave que los conecta.",
            ),
            notebook(
                "Say the join",
                "Di el join",
                "State which table is on the left, which is on the right, and what condition matches a pair. Continue when the relationship is unambiguous.",
                "Di qué tabla está a la izquierda, cuál a la derecha y qué condición empareja. Continúa cuando la relación sea inequívoca.",
            ),
            notebook(
                "Protect the change",
                "Protege el cambio",
                "If a crash can happen between two writes, they belong in one transaction. Pause and list the writes that must succeed together.",
                "Si un fallo puede ocurrir entre dos escrituras, pertenecen a una transacción. Pausa y enumera las escrituras que deben tener éxito juntas.",
            ),
        ],
        exercises=[
            exercise(
                "Design tables for students, courses, and enrollments. Identify the primary keys, foreign keys, and the many-to-many relationship.",
                "Diseña tablas para estudiantes, cursos e inscripciones. Identifica claves primarias, foráneas y la relación muchos-a-muchos.",
                "A student takes many courses and a course has many students; the enrollment table resolves it.",
                "Un estudiante toma muchos cursos y un curso tiene muchos estudiantes; la tabla de inscripción lo resuelve.",
                "students(id), courses(id), enrollments(student_id, course_id, grade) with a composite unique constraint.",
                "students(id), courses(id), enrollments(student_id, course_id, grade) con una restricción única compuesta.",
            ),
            exercise(
                "A query filters orders by customer email on every page load. Which column needs an index, and what write cost do you accept?",
                "Una consulta filtra pedidos por correo de cliente en cada carga. ¿Qué columna necesita un índice y qué coste de escritura aceptas?",
                "The join/filter column is the email; indexing it speeds reads but adds work on insert and update.",
                "La columna de filtro es el correo; indexarla acelera lecturas pero añade trabajo al insertar y actualizar.",
                "Index customers.email if lookups dominate; accept slightly slower customer writes and extra storage.",
                "Indexa customers.email si dominan las búsquedas; acepta escrituras de clientes algo más lentas y más almacenamiento.",
            ),
        ],
        quiz_data=quiz(
            "What does an index primarily improve?",
            "¿Qué mejora principalmente un índice?",
            [("Read lookups on selected columns", "Búsquedas de lectura en columnas seleccionadas"), ("The correctness of a transaction", "La corrección de una transacción"), ("The size of the database", "El tamaño de la base de datos")],
            0,
            "Correct. An index speeds lookups and joins, at a cost in storage and writes.",
            "Correcto. Un índice acelera búsquedas y joins, a cambio de almacenamiento y escrituras.",
            "Not quite. Correctness comes from constraints and transactions; indexes usually add size.",
            "No exactamente. La corrección viene de restricciones y transacciones; los índices suelen añadir tamaño.",
        ),
        mistakes_en=[
            "Repeating the same customer data in every order row.",
            "Using an inner join when unmatched left rows must be preserved.",
            "Adding indexes to every column without measuring the write cost.",
        ],
        mistakes_es=[
            "Repetir los mismos datos de cliente en cada pedido.",
            "Usar un inner join cuando deben conservarse filas izquierdas sin coincidencia.",
            "Añadir índices a todas las columnas sin medir el coste de escritura.",
        ],
        tips_en=[
            "Draw the entities and relationships before writing DDL.",
            "Test joins with a row that has no match.",
            "Keep transactions short and retry deadlocks explicitly.",
        ],
        tips_es=[
            "Dibuja las entidades y relaciones antes de escribir DDL.",
            "Prueba los joins con una fila que no tenga coincidencia.",
            "Mantén las transacciones cortas y reintenta bloqueos de forma explícita.",
        ],
        review=[
            review_card(
                "What is a foreign key?",
                "¿Qué es una clave foránea?",
                "A column that references a primary key in another table.",
                "Una columna que referencia una clave primaria de otra tabla.",
            ),
            review_card(
                "What does a transaction guarantee?",
                "¿Qué garantiza una transacción?",
                "All grouped changes commit together or roll back together.",
                "Todos los cambios agrupados se confirman o se revierten juntos.",
            ),
        ],
    ),
    lesson(
        slug="connectors-drivers-sdk-orm-mcp",
        track_slug="bootcamp-day-5",
        day=5,
        position=1,
        minutes=35,
        title_en="Connectors, drivers, SDKs, ORMs, and MCP",
        title_es="Conectores, drivers, SDKs, ORMs y MCP",
        summary_en="Know which layer you are using, what it hides, and where injection and pooling belong.",
        summary_es="Sabe qué capa usas, qué oculta y dónde encajan la inyección y el pooling.",
        objectives_en=[
            "Distinguish a driver, connector, SDK, ORM, and protocol adapter.",
            "Explain connection pooling and parameterized queries.",
            "Describe MCP as a tool/resource protocol, not a database driver.",
        ],
        objectives_es=[
            "Distinguir driver, conector, SDK, ORM y adaptador de protocolo.",
            "Explicar el pooling de conexiones y las consultas parametrizadas.",
            "Describir MCP como protocolo de herramientas y recursos, no como driver de base de datos.",
        ],
        explanation_en=(
            "A driver speaks the database's wire protocol. A connector is the package that wires a driver into "
            "a language or framework. An SDK wraps an external service with typed methods. An ORM maps objects "
            "to tables and generates SQL, which can speed development but can also hide expensive queries. MCP "
            "(Model Context Protocol) is different: it describes tools and resources that an AI client may call. "
            "It is not a database driver, and it should not be given autonomous permission to change production "
            "data.\n\n"
            "Two safety rules matter at every layer. First, use parameterized queries instead of string "
            "concatenation, so data cannot become SQL. Second, use a connection pool with a bounded size and a "
            "timeout, so traffic cannot exhaust the database. Understand what your abstraction generates: log "
            "slow queries, inspect the SQL, and keep migrations under version control."
        ),
        explanation_es=(
            "Un driver habla el protocolo de la base de datos. Un conector es el paquete que integra el driver en "
            "un lenguaje o framework. Un SDK envuelve un servicio externo con métodos tipados. Un ORM mapea "
            "objetos a tablas y genera SQL, lo que acelera el desarrollo pero puede ocultar consultas costosas. "
            "MCP (Model Context Protocol) es distinto: describe herramientas y recursos que un cliente de IA "
            "puede llamar. No es un driver de base de datos y no debe recibir permiso autónomo para cambiar datos "
            "de producción.\n\n"
            "Dos reglas de seguridad importan en toda capa. Primero, usa consultas parametrizadas en lugar de "
            "concatenar cadenas, para que los datos no se conviertan en SQL. Segundo, usa un pool de conexiones "
            "con tamaño y tiempo de espera acotados, para que el tráfico no agote la base de datos. Entiende qué "
            "genera tu abstracción: registra consultas lentas, inspecciona el SQL y mantén las migraciones bajo "
            "control de versiones."
        ),
        concepts=[
            concept(
                "Driver",
                "Driver",
                "Low-level code that implements a database's network protocol.",
                "Código de bajo nivel que implementa el protocolo de red de una base de datos.",
            ),
            concept(
                "ORM",
                "ORM",
                "A mapper between language objects and relational tables; convenient but not free.",
                "Un mapeador entre objetos del lenguaje y tablas relacionales; cómodo pero no gratis.",
            ),
            concept(
                "Parameterized query",
                "Consulta parametrizada",
                "A query where values travel separately from SQL text, preventing injection.",
                "Una consulta donde los valores viajan separados del texto SQL, evitando inyección.",
            ),
            concept(
                "MCP",
                "MCP",
                "A protocol for exposing tools and resources to an AI client under explicit permissions.",
                "Un protocolo para exponer herramientas y recursos a un cliente de IA con permisos explícitos.",
            ),
        ],
        examples=[
            example(
                "Parameterized query",
                "Consulta parametrizada",
                "python",
                "cursor.execute(\n    \"SELECT id, name FROM users WHERE email = ?\",\n    (email,),\n)",
                "The email is data, never SQL text. The driver handles quoting and typing.",
                "El correo es dato, nunca texto SQL. El driver se encarga de comillas y tipos.",
            ),
            example(
                "Bounded pool",
                "Pool acotado",
                "text",
                "pool = create_pool(min=1, max=10, timeout=3s, idle_timeout=30s)\nwith pool.connection() as db:\n    run_query(db)\n# connection returns to the pool even when the query fails",
                "A bound protects the database; a timeout prevents requests from waiting forever.",
                "Un límite protege la base de datos; un tiempo de espera evita esperas infinitas.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the layer",
                "Nombra la capa",
                "Say whether you are calling a driver, an SDK, an ORM, or a protocol adapter. Pause and explain one thing that layer hides from you.",
                "Di si llamas a un driver, un SDK, un ORM o un adaptador de protocolo. Pausa y explica una cosa que esa capa te oculta.",
            ),
            notebook(
                "Keep data separate",
                "Mantén los datos separados",
                "A parameter is a value, not SQL syntax. Continue when you can explain why ' OR 1=1 in an input is harmless with parameters.",
                "Un parámetro es un valor, no sintaxis SQL. Continúa cuando puedas explicar por qué ' OR 1=1 en una entrada es inofensivo con parámetros.",
            ),
            notebook(
                "Bound the connection",
                "Acota la conexión",
                "Every pool needs a maximum and a timeout. Pause and name what happens when all connections are busy.",
                "Todo pool necesita un máximo y un tiempo de espera. Pausa y nombra qué ocurre cuando todas las conexiones están ocupadas.",
            ),
        ],
        exercises=[
            exercise(
                "Rewrite this unsafe query with a parameter: \"SELECT * FROM users WHERE name = '\" + name + \"'\".",
                "Reescribe esta consulta insegura con un parámetro: \"SELECT * FROM users WHERE name = '\" + name + \"'\".",
                "Replace the concatenated value with a placeholder and pass name in the parameter list.",
                "Reemplaza el valor concatenado por un marcador y pasa name en la lista de parámetros.",
                "execute(\"SELECT * FROM users WHERE name = ?\", (name,)).",
                "execute(\"SELECT * FROM users WHERE name = ?\", (name,)).",
            ),
            exercise(
                "You enable an MCP server that can read and write files. List two permissions you would remove before using it with a study assistant.",
                "Activas un servidor MCP que puede leer y escribir archivos. Enumera dos permisos que quitarías antes de usarlo con un asistente de estudio.",
                "A study assistant needs lesson text, not arbitrary writes. Apply least privilege.",
                "Un asistente de estudio necesita texto de lecciones, no escrituras arbitrarias. Aplica mínimo privilegio.",
                "Remove write access and broad filesystem access; expose only a read-only lesson folder.",
                "Quita el acceso de escritura y el acceso amplio al sistema de archivos; expón solo una carpeta de lecciones de solo lectura.",
            ),
        ],
        quiz_data=quiz(
            "Which practice prevents SQL injection?",
            "¿Qué práctica evita la inyección SQL?",
            [("Parameterized queries", "Consultas parametrizadas"), ("String concatenation", "Concatenación de cadenas"), ("Disabling logs", "Desactivar registros")],
            0,
            "Correct. Parameters keep data separate from SQL syntax.",
            "Correcto. Los parámetros mantienen los datos separados de la sintaxis SQL.",
            "Not quite. Concatenation is the cause, and logs are unrelated.",
            "No exactamente. La concatenación es la causa y los registros no están relacionados.",
        ),
        mistakes_en=[
            "Treating an ORM as a guarantee of efficient queries.",
            "Giving an AI tool broad write access because it is convenient.",
            "Opening a new database connection for every request without a pool.",
        ],
        mistakes_es=[
            "Tratar un ORM como garantía de consultas eficientes.",
            "Dar a una herramienta de IA acceso amplio de escritura por comodidad.",
            "Abrir una conexión nueva por solicitud sin pool.",
        ],
        tips_en=[
            "Log the SQL an ORM generates for your slowest endpoint.",
            "Set pool max, timeout, and idle settings explicitly.",
            "Grant MCP tools the smallest scope that completes the task.",
        ],
        tips_es=[
            "Registra el SQL que genera el ORM en tu endpoint más lento.",
            "Configura explícitamente máximo, timeout e inactividad del pool.",
            "Concede a las herramientas MCP el menor alcance que complete la tarea.",
        ],
        review=[
            review_card(
                "Driver versus ORM?",
                "¿Driver frente a ORM?",
                "A driver speaks the protocol; an ORM maps objects to tables and generates SQL.",
                "Un driver habla el protocolo; un ORM mapea objetos a tablas y genera SQL.",
            ),
            review_card(
                "What is MCP?",
                "¿Qué es MCP?",
                "A protocol for exposing tools and resources to an AI client under explicit permissions.",
                "Un protocolo para exponer herramientas y recursos a un cliente de IA con permisos explícitos.",
            ),
        ],
    ),
    lesson(
        slug="rest-graphql-http-json-webhooks",
        track_slug="bootcamp-day-6",
        day=6,
        position=0,
        minutes=40,
        title_en="HTTP, REST, GraphQL, JSON, and webhooks",
        title_es="HTTP, REST, GraphQL, JSON y webhooks",
        summary_en="Design predictable interfaces with explicit resources, status codes, and event contracts.",
        summary_es="Diseña interfaces predecibles con recursos, códigos de estado y contratos de eventos explícitos.",
        objectives_en=[
            "Choose HTTP methods and status codes that match the operation.",
            "Compare REST resources with GraphQL queries.",
            "Validate JSON and secure a webhook with a signature.",
        ],
        objectives_es=[
            "Elegir métodos HTTP y códigos de estado que coincidan con la operación.",
            "Comparar recursos REST con consultas GraphQL.",
            "Validar JSON y proteger un webhook con firma.",
        ],
        explanation_en=(
            "HTTP is a request-response protocol. A method states the intent: GET reads, POST creates, PUT "
            "replaces, PATCH updates part of a resource, and DELETE removes. A status code states the outcome: "
            "200 success, 201 created, 400 bad request, 401 unauthenticated, 403 forbidden, 404 not found, 409 "
            "conflict, and 500 server error. REST models the system as resources with stable URLs. GET and PUT "
            "should be idempotent; repeating them must not create a second effect.\n\n"
            "GraphQL exposes a typed graph and lets the client ask for exact fields, which reduces over-fetching "
            "but adds query-complexity and authorization concerns. JSON is a data format, not a schema; validate "
            "shape, types, and limits at the boundary. A webhook is an HTTP callback: the sender posts an event, "
            "and the receiver must verify a signature, tolerate retries, and process idempotently."
        ),
        explanation_es=(
            "HTTP es un protocolo de solicitud-respuesta. El método declara la intención: GET lee, POST crea, PUT "
            "reemplaza, PATCH actualiza parte de un recurso y DELETE elimina. El código de estado declara el "
            "resultado: 200 éxito, 201 creado, 400 solicitud inválida, 401 no autenticado, 403 prohibido, 404 no "
            "encontrado, 409 conflicto y 500 error del servidor. REST modela el sistema como recursos con URLs "
            "estables. GET y PUT deberían ser idempotentes; repetirlos no debe crear un segundo efecto.\n\n"
            "GraphQL expone un grafo tipado y permite pedir campos exactos, lo que reduce el exceso de datos pero "
            "añade complejidad de consulta y autorización. JSON es un formato de datos, no un esquema; valida "
            "forma, tipos y límites en la frontera. Un webhook es una llamada HTTP de vuelta: el emisor publica un "
            "evento y el receptor debe verificar una firma, tolerar reintentos y procesar de forma idempotente."
        ),
        concepts=[
            concept(
                "Idempotency",
                "Idempotencia",
                "Repeating the same request has the same effect as sending it once.",
                "Repetir la misma solicitud tiene el mismo efecto que enviarla una vez.",
            ),
            concept(
                "Resource",
                "Recurso",
                "A stable, addressable thing such as /users/42 or /orders/9.",
                "Una cosa estable y direccionable como /users/42 o /orders/9.",
            ),
            concept(
                "Schema validation",
                "Validación de esquema",
                "Checking JSON shape, types, required fields, and limits before using it.",
                "Comprobar forma, tipos, campos obligatorios y límites del JSON antes de usarlo.",
            ),
            concept(
                "Webhook signature",
                "Firma de webhook",
                "A cryptographic proof that an event came from the expected sender.",
                "Una prueba criptográfica de que el evento vino del emisor esperado.",
            ),
        ],
        examples=[
            example(
                "A REST exchange",
                "Un intercambio REST",
                "http",
                "POST /api/tasks HTTP/1.1\nContent-Type: application/json\n\n{\"title\": \"Review loops\"}\n\nHTTP/1.1 201 Created\nLocation: /api/tasks/17\n{\"id\": 17, \"title\": \"Review loops\", \"completed\": false}",
                "POST creates; 201 and Location tell the client where the new resource lives.",
                "POST crea; 201 y Location dicen al cliente dónde vive el recurso nuevo.",
            ),
            example(
                "Verify before trusting",
                "Verifica antes de confiar",
                "python",
                "expected = hmac.new(secret, body, hashlib.sha256).hexdigest()\nif not hmac.compare_digest(expected, signature):\n    raise PermissionError(\"invalid webhook signature\")\nevent = json.loads(body)",
                "Verify the raw body before parsing or acting on it. Use a constant-time comparison.",
                "Verifica el cuerpo sin procesar antes de parsearlo o actuar. Usa una comparación de tiempo constante.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Choose the verb",
                "Elige el verbo",
                "Say whether the operation reads, creates, replaces, updates, or deletes. Pause and name the method and expected success code.",
                "Di si la operación lee, crea, reemplaza, actualiza o elimina. Pausa y nombra el método y el código de éxito esperado.",
            ),
            notebook(
                "Design the error",
                "Diseña el error",
                "A good error tells the client whether to fix the request, authenticate, wait, or retry. Continue when every failure has a code.",
                "Un buen error dice al cliente si debe corregir la solicitud, autenticarse, esperar o reintentar. Continúa cuando cada fallo tenga un código.",
            ),
            notebook(
                "Assume a retry",
                "Asume un reintento",
                "Networks duplicate requests. A webhook handler must recognize an event it already processed. Pause and name the idempotency key.",
                "Las redes duplican solicitudes. Un manejador de webhooks debe reconocer un evento ya procesado. Pausa y nombra la clave de idempotencia.",
            ),
        ],
        exercises=[
            exercise(
                "Design endpoints for listing, creating, reading, and deleting study tasks. Include methods and success codes.",
                "Diseña endpoints para listar, crear, leer y eliminar tareas de estudio. Incluye métodos y códigos de éxito.",
                "Use a collection URL and an item URL. Creation returns 201 and deletion often returns 204.",
                "Usa una URL de colección y una de elemento. La creación devuelve 201 y la eliminación suele devolver 204.",
                "GET /tasks 200; POST /tasks 201; GET /tasks/{id} 200; DELETE /tasks/{id} 204.",
                "GET /tasks 200; POST /tasks 201; GET /tasks/{id} 200; DELETE /tasks/{id} 204.",
            ),
            exercise(
                "A webhook may arrive twice. Describe the duplicate check and the response you return on the second delivery.",
                "Un webhook puede llegar dos veces. Describe la comprobación de duplicados y la respuesta en la segunda entrega.",
                "Store the event id with a unique constraint. On duplicate, acknowledge without repeating the side effect.",
                "Guarda el id del evento con una restricción única. En duplicado, confirma sin repetir el efecto secundario.",
                "Insert event id; if it already exists, return 200 and do nothing else.",
                "Inserta el id del evento; si ya existe, devuelve 200 y no hagas nada más.",
            ),
        ],
        quiz_data=quiz(
            "Which HTTP method should be idempotent?",
            "¿Qué método HTTP debería ser idempotente?",
            [("PUT", "PUT"), ("POST", "POST"), ("CONNECT", "CONNECT")],
            0,
            "Correct. Repeating a PUT with the same body should leave the resource in the same state.",
            "Correcto. Repetir un PUT con el mismo cuerpo debería dejar el recurso en el mismo estado.",
            "Not quite. POST commonly creates a new resource on each call.",
            "No exactamente. POST suele crear un recurso nuevo en cada llamada.",
        ),
        mistakes_en=[
            "Returning 200 for every outcome, including validation errors.",
            "Trusting a webhook body before verifying its signature.",
            "Using GET for an operation that changes data.",
        ],
        mistakes_es=[
            "Devolver 200 para todo, incluidos errores de validación.",
            "Confiar en el cuerpo de un webhook antes de verificar su firma.",
            "Usar GET para una operación que cambia datos.",
        ],
        tips_en=[
            "Write the success and error contract before the handler.",
            "Validate JSON at the boundary and reject unknown fields.",
            "Log request ids so retries can be traced.",
        ],
        tips_es=[
            "Escribe el contrato de éxito y error antes del manejador.",
            "Valida el JSON en la frontera y rechaza campos desconocidos.",
            "Registra ids de solicitud para rastrear reintentos.",
        ],
        review=[
            review_card(
                "What does 401 mean versus 403?",
                "¿Qué significa 401 frente a 403?",
                "401 means not authenticated; 403 means authenticated but not allowed.",
                "401 significa no autenticado; 403 significa autenticado pero sin permiso.",
            ),
            review_card(
                "Why are webhooks retried?",
                "¿Por qué se reintentan los webhooks?",
                "The sender cannot know whether a response was lost, so it retries until acknowledged.",
                "El emisor no sabe si se perdió la respuesta, así que reintenta hasta recibir confirmación.",
            ),
        ],
    ),
    lesson(
        slug="frontend-backend-auth",
        track_slug="bootcamp-day-6",
        day=6,
        position=1,
        minutes=40,
        title_en="Frontend, backend, and authentication",
        title_es="Frontend, backend y autenticación",
        summary_en="Keep trust on the server, render safely on the client, and separate authentication from authorization.",
        summary_es="Mantén la confianza en el servidor, renderiza con seguridad en el cliente y separa autenticación de autorización.",
        objectives_en=[
            "Describe the boundary between browser code and server code.",
            "Distinguish authentication from authorization.",
            "Name defenses for XSS, CSRF, and unsafe password storage.",
        ],
        objectives_es=[
            "Describir la frontera entre código del navegador y del servidor.",
            "Distinguir autenticación de autorización.",
            "Nombrar defensas para XSS, CSRF y almacenamiento inseguro de contraseñas.",
        ],
        explanation_en=(
            "The frontend runs in the learner's browser. It can render, validate for convenience, and call APIs, "
            "but the user controls it. Never trust a client-side check for permission or price. The backend owns "
            "the database, enforces rules, validates input, and returns only the data the caller may see. A clean "
            "API boundary makes both sides testable and lets the interface change without rewriting the rules.\n\n"
            "Authentication answers 'who are you?'; authorization answers 'may you do this?'. Passwords are "
            "hashed with a slow, salted algorithm, never stored or logged in plain text. Sessions use a secure, "
            "HTTP-only cookie; tokens need short lifetimes and careful storage. Escape user content to prevent "
            "XSS, use CSRF tokens or same-site cookies for state-changing requests, and configure CORS as a "
            "browser policy, not as authentication."
        ),
        explanation_es=(
            "El frontend se ejecuta en el navegador del estudiante. Puede renderizar, validar por comodidad y "
            "llamar APIs, pero el usuario lo controla. Nunca confíes en una comprobación del cliente para permisos "
            "o precios. El backend posee la base de datos, aplica reglas, valida entrada y devuelve solo los datos "
            "que quien llama puede ver. Una frontera de API limpia hace probable ambos lados y permite cambiar la "
            "interfaz sin reescribir las reglas.\n\n"
            "La autenticación responde '¿quién eres?'; la autorización responde '¿puedes hacer esto?'. Las "
            "contraseñas se hashean con un algoritmo lento y con sal, nunca se guardan ni registran en texto "
            "plano. Las sesiones usan una cookie segura y HTTP-only; los tokens necesitan vida corta y "
            "almacenamiento cuidadoso. Escapa el contenido del usuario para prevenir XSS, usa tokens CSRF o "
            "cookies same-site para cambios de estado y configura CORS como política del navegador, no como "
            "autenticación."
        ),
        concepts=[
            concept(
                "Authentication",
                "Autenticación",
                "Proving identity with a password, passkey, or trusted provider.",
                "Probar identidad con contraseña, passkey o proveedor confiable.",
            ),
            concept(
                "Authorization",
                "Autorización",
                "Deciding whether an authenticated actor may perform an action.",
                "Decidir si un actor autenticado puede realizar una acción.",
            ),
            concept(
                "XSS",
                "XSS",
                "Injecting executable content into a page that another user views.",
                "Inyectar contenido ejecutable en una página que otro usuario ve.",
            ),
            concept(
                "CSRF",
                "CSRF",
                "Tricking a logged-in browser into sending an unwanted state-changing request.",
                "Engañar a un navegador autenticado para enviar una solicitud no deseada que cambia estado.",
            ),
        ],
        examples=[
            example(
                "Server-side authorization",
                "Autorización en el servidor",
                "python",
                "task = db.get_task(task_id)\nif task is None:\n    raise NotFound()\nif task.owner_id != current_user.id:\n    raise Forbidden()\nreturn task",
                "The browser may hide the button, but the server still checks ownership.",
                "El navegador puede ocultar el botón, pero el servidor sigue comprobando la propiedad.",
            ),
            example(
                "Safe rendering",
                "Renderizado seguro",
                "javascript",
                "// Prefer text nodes over HTML injection.\nconst node = document.createElement(\"p\");\nnode.textContent = learnerName;\ncontainer.append(node);",
                "textContent treats the value as text. innerHTML would parse it as markup.",
                "textContent trata el valor como texto. innerHTML lo interpretaría como marcado.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Move the rule",
                "Mueve la regla",
                "If a rule protects money, privacy, or permissions, it belongs on the server. Pause and name one client-side check you would duplicate.",
                "Si una regla protege dinero, privacidad o permisos, pertenece al servidor. Pausa y nombra una comprobación del cliente que duplicarías.",
            ),
            notebook(
                "Separate the questions",
                "Separa las preguntas",
                "Who are you is authentication; may you do this is authorization. Continue when you can classify a failed login and a forbidden delete.",
                "Quién eres es autenticación; puedes hacer esto es autorización. Continúa cuando puedas clasificar un inicio fallido y un borrado prohibido.",
            ),
            notebook(
                "Escape the content",
                "Escapa el contenido",
                "User text is data, not markup. Pause and explain why a profile name containing a script tag must not execute.",
                "El texto del usuario es dato, no marcado. Pausa y explica por qué un nombre de perfil con una etiqueta script no debe ejecutarse.",
            ),
        ],
        exercises=[
            exercise(
                "A course page hides the delete button for non-owners. Explain why the API still needs an ownership check.",
                "Una página de curso oculta el botón de borrar a quienes no son dueños. Explica por qué la API aún necesita comprobar la propiedad.",
                "The user can call the API directly, modify JavaScript, or replay a request.",
                "El usuario puede llamar la API directamente, modificar JavaScript o repetir una solicitud.",
                "The UI is a convenience; only the server can enforce the rule against a hostile client.",
                "La interfaz es una comodidad; solo el servidor puede aplicar la regla frente a un cliente hostil.",
            ),
            exercise(
                "List the storage and transport rules for a password and a session cookie.",
                "Enumera las reglas de almacenamiento y transporte para una contraseña y una cookie de sesión.",
                "Password: slow hash + salt. Cookie: Secure, HTTP-only, SameSite, bounded lifetime.",
                "Contraseña: hash lento + sal. Cookie: Secure, HTTP-only, SameSite, vida acotada.",
                "Never store the password; store a salted hash. Send the cookie only over HTTPS with HttpOnly and SameSite.",
                "Nunca guardes la contraseña; guarda un hash con sal. Envía la cookie solo por HTTPS con HttpOnly y SameSite.",
            ),
        ],
        quiz_data=quiz(
            "A logged-in user tries to delete another user's task. What failed?",
            "Un usuario autenticado intenta borrar la tarea de otro. ¿Qué falló?",
            [("Authorization", "Autorización"), ("Authentication", "Autenticación"), ("Compilation", "Compilación")],
            0,
            "Correct. The user is known, but the action is not permitted.",
            "Correcto. El usuario es conocido, pero la acción no está permitida.",
            "Not quite. Authentication succeeded; permission is the missing check.",
            "No exactamente. La autenticación tuvo éxito; falta la comprobación de permiso.",
        ),
        mistakes_en=[
            "Relying on hidden buttons or client-side validation for security.",
            "Storing passwords in plain text or logging them.",
            "Using CORS as if it were authentication.",
        ],
        mistakes_es=[
            "Confiar en botones ocultos o validación del cliente para seguridad.",
            "Guardar contraseñas en texto plano o registrarlas.",
            "Usar CORS como si fuera autenticación.",
        ],
        tips_en=[
            "Write the permission rule next to every protected endpoint.",
            "Default to deny and grant the smallest role.",
            "Escape output by default; opt into raw HTML only with a sanitizer.",
        ],
        tips_es=[
            "Escribe la regla de permiso junto a cada endpoint protegido.",
            "Por defecto niega y concede el rol más pequeño.",
            "Escapa la salida por defecto; acepta HTML crudo solo con un sanitizador.",
        ],
        review=[
            review_card(
                "Authentication versus authorization?",
                "¿Autenticación frente a autorización?",
                "Authentication proves identity; authorization decides permission.",
                "La autenticación prueba identidad; la autorización decide permiso.",
            ),
            review_card(
                "Why hash passwords?",
                "¿Por qué hashear contraseñas?",
                "A slow salted hash limits damage if the database leaks.",
                "Un hash lento con sal limita el daño si la base se filtra.",
            ),
        ],
    ),
    lesson(
        slug="git-debugging-testing-solid-patterns",
        track_slug="bootcamp-day-6",
        day=6,
        position=2,
        minutes=40,
        title_en="Git, debugging, testing, SOLID, and patterns",
        title_es="Git, depuración, pruebas, SOLID y patrones",
        summary_en="Make changes reversible, find causes before fixes, and let tests protect behavior.",
        summary_es="Haz los cambios reversibles, encuentra causas antes de corregir y deja que las pruebas protejan el comportamiento.",
        objectives_en=[
            "Use small commits and branches to keep work reversible.",
            "Debug with a hypothesis, evidence, and one change at a time.",
            "Choose a test level and apply SOLID where it reduces coupling.",
        ],
        objectives_es=[
            "Usar commits y ramas pequeños para mantener el trabajo reversible.",
            "Depurar con hipótesis, evidencia y un cambio a la vez.",
            "Elegir un nivel de prueba y aplicar SOLID donde reduzca acoplamiento.",
        ],
        explanation_en=(
            "Git records snapshots. A small commit with one purpose is easy to review, revert, and bisect. A "
            "branch isolates work in progress; a pull request makes the change discussable. Commit messages "
            "should say why, not only what. Before debugging, reproduce the failure and write down the expected "
            "and actual behavior. Form one hypothesis, gather evidence, change one thing, and re-run the same "
            "check. Random edits destroy the information you need.\n\n"
            "Tests protect behavior at different levels: unit tests isolate a function, integration tests cross "
            "a boundary, and end-to-end tests exercise a user journey. Write the failing test before the fix when "
            "possible. SOLID is a set of design heuristics: one reason to change, open for extension but closed "
            "for modification, substitutable subtypes, small interfaces, and dependency inversion. Patterns are "
            "named solutions; use one when the problem repeats, not as decoration."
        ),
        explanation_es=(
            "Git guarda instantáneas. Un commit pequeño con un propósito es fácil de revisar, revertir y "
            "bisecar. Una rama aísla el trabajo en curso; una pull request hace la cambio discutible. Los "
            "mensajes de commit deben decir por qué, no solo qué. Antes de depurar, reproduce el fallo y escribe "
            "el comportamiento esperado y el real. Formula una hipótesis, reúne evidencia, cambia una cosa y "
            "vuelve a ejecutar la misma comprobación. Las ediciones al azar destruyen la información necesaria.\n\n"
            "Las pruebas protegen el comportamiento en niveles: una prueba unitaria aísla una función, una de "
            "integración cruza una frontera y una de extremo a extremo recorre un viaje de usuario. Escribe la "
            "prueba que falla antes de la corrección cuando sea posible. SOLID es un conjunto de heurísticas: una "
            "razón para cambiar, abierto a extensión pero cerrado a modificación, subtipos sustituibles, "
            "interfaces pequeñas e inversión de dependencias. Los patrones son soluciones con nombre; úsalos "
            "cuando el problema se repite, no como decoración."
        ),
        concepts=[
            concept(
                "Bisect",
                "Bisección",
                "A Git search that finds the commit that introduced a behavior.",
                "Una búsqueda de Git que encuentra el commit que introdujo un comportamiento.",
            ),
            concept(
                "Regression test",
                "Prueba de regresión",
                "A test that reproduces a fixed bug so it cannot return silently.",
                "Una prueba que reproduce un error corregido para que no vuelva en silencio.",
            ),
            concept(
                "Single responsibility",
                "Responsabilidad única",
                "A module has one reason to change.",
                "Un módulo tiene una sola razón para cambiar.",
            ),
            concept(
                "Dependency inversion",
                "Inversión de dependencias",
                "High-level policy depends on an interface, not a concrete tool.",
                "La política de alto nivel depende de una interfaz, no de una herramienta concreta.",
            ),
        ],
        examples=[
            example(
                "A reversible change",
                "Un cambio reversible",
                "bash",
                "git switch -c fix/empty-average\ngit add backend/tests/test_average.py\ngit commit -m \"test: reproduce empty average crash\"\n# then fix and commit the implementation separately",
                "The failing test and the fix are separate, reviewable commits.",
                "La prueba que falla y la corrección son commits separados y revisables.",
            ),
            example(
                "A debugging loop",
                "Un ciclo de depuración",
                "text",
                "1. Reproduce with a minimal input\n2. Record expected and actual\n3. State one hypothesis\n4. Gather evidence (log, trace, test)\n5. Change one thing\n6. Re-run the same check",
                "If the check still fails, the hypothesis was wrong; do not stack another guess on top.",
                "Si la comprobación sigue fallando, la hipótesis era falsa; no apiles otra conjetura encima.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Make it reversible",
                "Hazlo reversible",
                "One commit, one purpose, one reason to revert. Pause and split a change that mixes a bug fix with a rename.",
                "Un commit, un propósito, una razón para revertir. Pausa y divide un cambio que mezcla una corrección con un renombrado.",
            ),
            notebook(
                "Find the cause",
                "Encuentra la causa",
                "A fix without a reproduced cause is a guess. Continue when you can state the failing input and the exact wrong value.",
                "Una corrección sin causa reproducida es una conjetura. Continúa cuando puedas indicar la entrada que falla y el valor incorrecto exacto.",
            ),
            notebook(
                "Protect the behavior",
                "Protege el comportamiento",
                "Write the smallest test that fails for the right reason, then make it pass. Pause before adding a second behavior.",
                "Escribe la prueba más pequeña que falle por la razón correcta y luego hazla pasar. Pausa antes de añadir un segundo comportamiento.",
            ),
        ],
        exercises=[
            exercise(
                "A function returns the wrong total only when the cart is empty. Write the failing test, then describe the minimal fix.",
                "Una función devuelve el total incorrecto solo cuando el carrito está vacío. Escribe la prueba que falla y describe la corrección mínima.",
                "The test should assert total([]) == 0. The fix is an explicit empty case, not a special case for every caller.",
                "La prueba debe afirmar total([]) == 0. La corrección es un caso vacío explícito, no un caso especial en cada llamador.",
                "test_empty_cart_returns_zero; then if not items: return 0 at the start of total.",
                "test_empty_cart_returns_zero; luego if not items: return 0 al inicio de total.",
            ),
            exercise(
                "A class reads a file, parses JSON, validates fields, and writes to a database. Name two responsibilities to extract.",
                "Una clase lee un archivo, parsea JSON, valida campos y escribe en una base de datos. Nombra dos responsabilidades a extraer.",
                "Separate I/O from parsing and validation. The class should coordinate, not do everything.",
                "Separa la E/S del parseo y la validación. La clase debe coordinar, no hacerlo todo.",
                "Extract a loader (read/parse) and a repository (write); keep validation in its own function or schema.",
                "Extrae un cargador (leer/parsear) y un repositorio (escribir); mantén la validación en su propia función o esquema.",
            ),
        ],
        quiz_data=quiz(
            "Which principle says a module should have one reason to change?",
            "¿Qué principio dice que un módulo debe tener una razón para cambiar?",
            [("Single responsibility", "Responsabilidad única"), ("Open/closed", "Abierto/cerrado"), ("Liskov substitution", "Sustitución de Liskov")],
            0,
            "Correct. Single responsibility is about one axis of change.",
            "Correcto. La responsabilidad única trata de un solo eje de cambio.",
            "Not quite. Open/closed is about extending behavior without modifying existing code.",
            "No exactamente. Abierto/cerrado trata de extender comportamiento sin modificar código existente.",
        ),
        mistakes_en=[
            "Mixing unrelated changes in one commit.",
            "Changing several things during debugging without re-running the same check.",
            "Adding a pattern before the problem it solves actually appears.",
        ],
        mistakes_es=[
            "Mezclar cambios no relacionados en un commit.",
            "Cambiar varias cosas al depurar sin repetir la misma comprobación.",
            "Añadir un patrón antes de que aparezca el problema que resuelve.",
        ],
        tips_en=[
            "Commit the failing test separately from the fix.",
            "Keep a debugging log with hypothesis and evidence.",
            "Name the behavior a test protects in its title.",
        ],
        tips_es=[
            "Haz commit de la prueba que falla por separado de la corrección.",
            "Mantén un registro de depuración con hipótesis y evidencia.",
            "Nombra en el título la conducta que protege la prueba.",
        ],
        review=[
            review_card(
                "What is a regression test?",
                "¿Qué es una prueba de regresión?",
                "A test that reproduces a fixed bug so it cannot return unnoticed.",
                "Una prueba que reproduce un error corregido para que no vuelva sin aviso.",
            ),
            review_card(
                "What is dependency inversion?",
                "¿Qué es la inversión de dependencias?",
                "High-level code depends on an interface, not a concrete implementation.",
                "El código de alto nivel depende de una interfaz, no de una implementación concreta.",
            ),
        ],
    ),
    lesson(
        slug="linux-networking-security",
        track_slug="bootcamp-day-7",
        day=7,
        position=0,
        minutes=40,
        title_en="Linux, networking, and security basics",
        title_es="Linux, redes y fundamentos de seguridad",
        summary_en="Navigate a Linux host, reason about ports and DNS, and apply least privilege.",
        summary_es="Navega un host Linux, razona sobre puertos y DNS y aplica mínimo privilegio.",
        objectives_en=[
            "Use the shell to inspect files, permissions, processes, and ports.",
            "Explain DNS, TCP, TLS, and the request path.",
            "Apply least privilege, patching, and input validation.",
        ],
        objectives_es=[
            "Usar la shell para inspeccionar archivos, permisos, procesos y puertos.",
            "Explicar DNS, TCP, TLS y el camino de una solicitud.",
            "Aplicar mínimo privilegio, parches y validación de entrada.",
        ],
        explanation_en=(
            "Linux exposes the system as files, processes, and permissions. pwd, ls, cd, and cat inspect the "
            "filesystem; ps and top show processes; ss -ltnp shows listening TCP ports; chmod and chown control "
            "access. A permission mode such as 600 means the owner can read and write, while group and others "
            "have no access. Run services as an unprivileged user and grant only the access they need.\n\n"
            "A request travels through DNS to resolve a name, TCP to open a connection, TLS to encrypt and "
            "authenticate, HTTP to carry the request, and the server to validate and respond. Security is a set "
            "of layers: patch dependencies, validate input, parameterize queries, hash secrets, limit network "
            "exposure, and log without leaking sensitive values. Never run learner-submitted code on the host; "
            "use an isolated sandbox or do not run it at all."
        ),
        explanation_es=(
            "Linux expone el sistema como archivos, procesos y permisos. pwd, ls, cd y cat inspeccionan el sistema "
            "de archivos; ps y top muestran procesos; ss -ltnp muestra puertos TCP en escucha; chmod y chown "
            "controlan el acceso. Un modo como 600 significa que el dueño puede leer y escribir, mientras que "
            "grupo y otros no tienen acceso. Ejecuta servicios como usuario sin privilegios y concede solo el "
            "acceso necesario.\n\n"
            "Una solicitud viaja por DNS para resolver un nombre, TCP para abrir conexión, TLS para cifrar y "
            "autenticar, HTTP para llevar la solicitud y el servidor para validar y responder. La seguridad es un "
            "conjunto de capas: parchea dependencias, valida entrada, parametriza consultas, hashea secretos, "
            "limita la exposición de red y registra sin filtrar valores sensibles. Nunca ejecutes código enviado "
            "por estudiantes en el host; usa un sandbox aislado o no lo ejecutes."
        ),
        concepts=[
            concept(
                "Permission mode",
                "Modo de permisos",
                "Read, write, and execute bits for owner, group, and others.",
                "Bits de lectura, escritura y ejecución para dueño, grupo y otros.",
            ),
            concept(
                "Listening port",
                "Puerto en escucha",
                "A local endpoint where a service accepts connections.",
                "Un extremo local donde un servicio acepta conexiones.",
            ),
            concept(
                "TLS",
                "TLS",
                "Encryption and identity verification for data in transit.",
                "Cifrado y verificación de identidad para datos en tránsito.",
            ),
            concept(
                "Least privilege",
                "Mínimo privilegio",
                "Giving a user or process only the permissions required for its task.",
                "Dar a un usuario o proceso solo los permisos necesarios para su tarea.",
            ),
        ],
        examples=[
            example(
                "Inspect a host",
                "Inspecciona un host",
                "bash",
                "pwd\nls -la\nps -ef | head\nss -ltnp\nsudo -l",
                "These commands answer: where am I, what is here, what runs, what listens, and what may I elevate to.",
                "Estos comandos responden: dónde estoy, qué hay aquí, qué se ejecuta, qué escucha y a qué puedo elevar.",
            ),
            example(
                "Protect a secret file",
                "Protege un archivo secreto",
                "bash",
                "chmod 600 .env\nls -l .env\n# -rw------- 1 learner learner ... .env",
                "Only the owner can read or write. Never commit this file.",
                "Solo el dueño puede leer o escribir. Nunca hagas commit de este archivo.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Ask the host",
                "Pregunta al host",
                "Before changing anything, inspect: files, processes, ports, permissions. Pause and name the command that shows listening sockets.",
                "Antes de cambiar nada, inspecciona: archivos, procesos, puertos, permisos. Pausa y nombra el comando que muestra sockets en escucha.",
            ),
            notebook(
                "Follow the request",
                "Sigue la solicitud",
                "DNS finds the address, TCP connects, TLS secures, HTTP asks, the server answers. Continue when you can place each layer in order.",
                "DNS encuentra la dirección, TCP conecta, TLS asegura, HTTP pregunta, el servidor responde. Continúa cuando puedas ordenar cada capa.",
            ),
            notebook(
                "Reduce the blast radius",
                "Reduce el radio de daño",
                "If a service is compromised, what can it reach? Pause and list one permission or network path you would remove.",
                "Si un servicio se compromete, ¿a qué puede llegar? Pausa y enumera un permiso o camino de red que quitarías.",
            ),
        ],
        exercises=[
            exercise(
                "A file contains an API key and currently has mode 644. Explain the risk and the command that limits it to the owner.",
                "Un archivo contiene una clave de API y tiene modo 644. Explica el riesgo y el comando que lo limita al dueño.",
                "644 allows group and others to read. 600 allows only the owner.",
                "644 permite leer a grupo y otros. 600 permite solo al dueño.",
                "Risk: other users can read the key. Fix: chmod 600 file.",
                "Riesgo: otros usuarios pueden leer la clave. Solución: chmod 600 archivo.",
            ),
            exercise(
                "List three controls that reduce the impact of a web application vulnerability.",
                "Enumera tres controles que reducen el impacto de una vulnerabilidad de aplicación web.",
                "Think about input, privilege, and exposure: validation, least privilege, network limits.",
                "Piensa en entrada, privilegio y exposición: validación, mínimo privilegio, límites de red.",
                "Validate and parameterize input, run as a low-privilege user, and expose only required ports.",
                "Valida y parametriza la entrada, ejecuta como usuario de bajos privilegios y expón solo los puertos necesarios.",
            ),
        ],
        quiz_data=quiz(
            "What does chmod 600 allow?",
            "¿Qué permite chmod 600?",
            [("Owner read/write; group and others none", "Lectura/escritura del dueño; nada para grupo y otros"), ("Everyone read/write", "Lectura/escritura para todos"), ("Only execute for everyone", "Solo ejecución para todos")],
            0,
            "Correct. 6 is read plus write for the owner; the two zeros remove group and other access.",
            "Correcto. 6 es lectura más escritura para el dueño; los dos ceros quitan acceso a grupo y otros.",
            "Not quite. 666 would allow everyone read/write.",
            "No exactamente. 666 permitiría lectura/escritura a todos.",
        ),
        mistakes_en=[
            "Running a service as root because it is easier.",
            "Committing .env files or printing secrets in logs.",
            "Exposing a database port to the internet without a firewall.",
        ],
        mistakes_es=[
            "Ejecutar un servicio como root porque es más fácil.",
            "Hacer commit de archivos .env o imprimir secretos en registros.",
            "Exponer un puerto de base de datos a internet sin firewall.",
        ],
        tips_en=[
            "Inspect before changing; record the command output.",
            "Use a separate low-privilege user for each service.",
            "Patch dependencies and rotate secrets on a schedule.",
        ],
        tips_es=[
            "Inspecciona antes de cambiar; registra la salida del comando.",
            "Usa un usuario separado de bajos privilegios para cada servicio.",
            "Parchea dependencias y rota secretos de forma programada.",
        ],
        review=[
            review_card(
                "What is least privilege?",
                "¿Qué es el mínimo privilegio?",
                "Granting only the access required for the task, nothing more.",
                "Conceder solo el acceso necesario para la tarea, nada más.",
            ),
            review_card(
                "What does TLS provide?",
                "¿Qué proporciona TLS?",
                "Encryption in transit and verification of the server's identity.",
                "Cifrado en tránsito y verificación de la identidad del servidor.",
            ),
        ],
    ),
    lesson(
        slug="ai-ml-llms",
        track_slug="bootcamp-day-7",
        day=7,
        position=1,
        minutes=40,
        title_en="AI, machine learning, and LLMs",
        title_es="IA, aprendizaje automático y LLMs",
        summary_en="Understand learning from data, honest evaluation, and the limits of language models.",
        summary_es="Comprende el aprendizaje a partir de datos, la evaluación honesta y los límites de los modelos de lenguaje.",
        objectives_en=[
            "Distinguish supervised, unsupervised, and reinforcement learning.",
            "Explain training, validation, test sets, and overfitting.",
            "Describe tokens, context, RAG, and hallucination guardrails for LLMs.",
        ],
        objectives_es=[
            "Distinguir aprendizaje supervisado, no supervisado y por refuerzo.",
            "Explicar entrenamiento, validación, prueba y sobreajuste.",
            "Describir tokens, contexto, RAG y barreras contra alucinaciones en LLMs.",
        ],
        explanation_en=(
            "Machine learning fits a model to examples instead of writing every rule by hand. Supervised "
            "learning uses labeled pairs, such as an email and its spam label. Unsupervised learning looks for "
            "structure without labels, such as clusters. Reinforcement learning learns from rewards and "
            "penalties. The model must be judged on data it did not train on: a validation set for tuning and a "
            "test set for the final estimate. Overfitting means memorizing training examples and failing on new "
            "ones.\n\n"
            "A large language model predicts the next token from context. It can write fluent text without "
            "knowing whether the text is true. The context window is a hard limit, so long documents must be "
            "retrieved and inserted selectively. Retrieval-augmented generation (RAG) grounds answers in "
            "sources, but it does not guarantee correctness. Use citations, refusal rules, evaluation sets, "
            "human review, and least-privilege tools. Never present a scripted tutor as an LLM."
        ),
        explanation_es=(
            "El aprendizaje automático ajusta un modelo a ejemplos en lugar de escribir cada regla a mano. El "
            "aprendizaje supervisado usa pares etiquetados, como un correo y su etiqueta de spam. El no "
            "supervisado busca estructura sin etiquetas, como grupos. El aprendizaje por refuerzo aprende de "
            "recompensas y penalizaciones. El modelo debe evaluarse con datos que no vio: un conjunto de "
            "validación para ajustar y uno de prueba para la estimación final. El sobreajuste significa memorizar "
            "ejemplos de entrenamiento y fallar con los nuevos.\n\n"
            "Un modelo de lenguaje grande predice el siguiente token a partir del contexto. Puede escribir texto "
            "fluido sin saber si es verdadero. La ventana de contexto es un límite duro, así que los documentos "
            "largos deben recuperarse e insertarse de forma selectiva. La generación aumentada por recuperación "
            "(RAG) fundamenta respuestas en fuentes, pero no garantiza corrección. Usa citas, reglas de rechazo, "
            "conjuntos de evaluación, revisión humana y herramientas de mínimo privilegio. Nunca presentes un "
            "tutor guionizado como un LLM."
        ),
        concepts=[
            concept(
                "Supervised learning",
                "Aprendizaje supervisado",
                "Learning a mapping from labeled inputs to known outputs.",
                "Aprender un mapeo de entradas etiquetadas a salidas conocidas.",
            ),
            concept(
                "Overfitting",
                "Sobreajuste",
                "Low training error but poor performance on new data.",
                "Error bajo en entrenamiento pero mal rendimiento con datos nuevos.",
            ),
            concept(
                "Token",
                "Token",
                "A unit of text, roughly a word piece, that a language model processes.",
                "Una unidad de texto, aproximadamente un fragmento de palabra, que procesa un modelo de lenguaje.",
            ),
            concept(
                "RAG",
                "RAG",
                "Retrieval-augmented generation: retrieve relevant sources, then answer with them in context.",
                "Generación aumentada por recuperación: recupera fuentes relevantes y responde con ellas en contexto.",
            ),
        ],
        examples=[
            example(
                "Split before evaluating",
                "Divide antes de evaluar",
                "text",
                "train: 70%  -> fit parameters\nvalidation: 15% -> choose hyperparameters\ntest: 15% -> report one honest score",
                "Tuning on the test set leaks information and inflates the final score.",
                "Ajustar con el conjunto de prueba filtra información e infla la puntuación final.",
            ),
            example(
                "A bounded prompt",
                "Un prompt acotado",
                "text",
                "You are a study assistant. Use only the provided lesson excerpts.\nIf the answer is not present, say \"Not in this lesson.\"\nCite the excerpt id. Do not call tools or execute code.",
                "The prompt defines sources, refusal behavior, and a strict permission boundary.",
                "El prompt define fuentes, comportamiento de rechazo y un límite estricto de permisos.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the labels",
                "Nombra las etiquetas",
                "If you have inputs and expected outputs, the task is supervised. Pause and label one example from your own study data.",
                "Si tienes entradas y salidas esperadas, la tarea es supervisada. Pausa y etiqueta un ejemplo de tus propios datos de estudio.",
            ),
            notebook(
                "Keep the test set clean",
                "Mantén limpio el conjunto de prueba",
                "Every peek at the test set is a small leak. Continue when you can explain why tuning must use validation data.",
                "Cada mirada al conjunto de prueba es una pequeña fuga. Continúa cuando puedas explicar por qué el ajuste debe usar validación.",
            ),
            notebook(
                "Ground the answer",
                "Fundamenta la respuesta",
                "An LLM answer without a source is a draft, not evidence. Pause and name one place where your tutor must say 'not in this lesson'.",
                "Una respuesta de LLM sin fuente es un borrador, no evidencia. Pausa y nombra un lugar donde tu tutor debe decir 'no está en esta lección'.",
            ),
        ],
        exercises=[
            exercise(
                "A model scores 99% on training data and 62% on test data. Name the likely problem and two responses.",
                "Un modelo obtiene 99% en entrenamiento y 62% en prueba. Nombra el problema probable y dos respuestas.",
                "The gap suggests overfitting. More data, regularization, or a simpler model may help.",
                "La brecha sugiere sobreajuste. Más datos, regularización o un modelo más simple pueden ayudar.",
                "Overfitting; collect more diverse data and simplify or regularize the model.",
                "Sobreajuste; reúne datos más diversos y simplifica o regulariza el modelo.",
            ),
            exercise(
                "Design a refusal rule for a tutor that must not invent CS50 solutions. State the allowed sources and the fallback sentence.",
                "Diseña una regla de rechazo para un tutor que no debe inventar soluciones de CS50. Declara las fuentes permitidas y la frase de respaldo.",
                "Allowed: lesson text and hints. Fallback: say the answer is not in the provided material and offer a concept hint.",
                "Permitido: texto de lección y pistas. Respaldo: decir que la respuesta no está en el material y ofrecer una pista conceptual.",
                "Use only lesson excerpts; if absent, say 'I do not have that in the Academy material' and suggest a smaller step.",
                "Usa solo extractos de lección; si falta, di 'No tengo eso en el material de Academy' y sugiere un paso más pequeño.",
            ),
        ],
        quiz_data=quiz(
            "Which dataset should be used for the final honest performance estimate?",
            "¿Qué conjunto debe usarse para la estimación final y honesta del rendimiento?",
            [("The test set", "El conjunto de prueba"), ("The training set", "El conjunto de entrenamiento"), ("The validation set used for tuning", "El conjunto de validación usado para ajustar")],
            0,
            "Correct. The test set stays untouched until the final estimate.",
            "Correcto. El conjunto de prueba se mantiene intacto hasta la estimación final.",
            "Not quite. Training performance is optimistic, and validation was used for tuning.",
            "No exactamente. El rendimiento de entrenamiento es optimista y la validación se usó para ajustar.",
        ),
        mistakes_en=[
            "Reporting training accuracy as if it were real-world accuracy.",
            "Assuming fluent LLM text is factual.",
            "Giving a model unrestricted tools and calling that safety.",
        ],
        mistakes_es=[
            "Reportar la precisión de entrenamiento como si fuera la del mundo real.",
            "Suponer que el texto fluido de un LLM es fáctico.",
            "Dar a un modelo herramientas sin restricciones y llamarlo seguridad.",
        ],
        tips_en=[
            "Write the evaluation metric before training.",
            "Keep a small, human-checked golden set.",
            "Label guided fallbacks honestly in the interface.",
        ],
        tips_es=[
            "Escribe la métrica de evaluación antes de entrenar.",
            "Mantén un conjunto dorado pequeño verificado por humanos.",
            "Etiqueta honestamente los respaldos guiados en la interfaz.",
        ],
        review=[
            review_card(
                "What is overfitting?",
                "¿Qué es el sobreajuste?",
                "Memorizing training data so performance drops on new data.",
                "Memorizar datos de entrenamiento de modo que el rendimiento cae con datos nuevos.",
            ),
            review_card(
                "What does RAG add?",
                "¿Qué añade RAG?",
                "Retrieved sources in the context so answers can be grounded and cited.",
                "Fuentes recuperadas en el contexto para fundamentar y citar respuestas.",
            ),
        ],
    ),
    lesson(
        slug="devops-cloud",
        track_slug="bootcamp-day-7",
        day=7,
        position=2,
        minutes=35,
        title_en="DevOps and cloud foundations",
        title_es="Fundamentos de DevOps y nube",
        summary_en="Automate the path from commit to running service, with observability and a rollback.",
        summary_es="Automatiza el camino del commit al servicio en ejecución, con observabilidad y reversión.",
        objectives_en=[
            "Describe a CI/CD pipeline and the checks at each stage.",
            "Explain containers and infrastructure as code.",
            "Name the signals, secrets, and rollback plan for a deployment.",
        ],
        objectives_es=[
            "Describir un pipeline CI/CD y las comprobaciones de cada etapa.",
            "Explicar contenedores e infraestructura como código.",
            "Nombrar señales, secretos y plan de reversión de un despliegue.",
        ],
        explanation_en=(
            "DevOps shortens the feedback loop between a change and a reliable running service. Continuous "
            "integration builds and tests every change; continuous delivery keeps the artifact deployable; "
            "continuous deployment sends it automatically after the gates pass. A pipeline should run lint, "
            "tests, a build, dependency and secret scans, then deploy to an environment with a health check. If "
            "a gate fails, stop; do not skip it to save time.\n\n"
            "A container packages an application with its runtime, which reduces 'works on my machine' failures. "
            "Infrastructure as code describes networks, databases, and permissions in versioned files. "
            "Observability means logs, metrics, and traces that answer whether the service is healthy. Secrets "
            "belong in a managed secret store, never in the repository. A deployment needs a rollback plan, a "
            "migration strategy, and a clear owner."
        ),
        explanation_es=(
            "DevOps acorta el ciclo de retroalimentación entre un cambio y un servicio confiable en ejecución. "
            "La integración continua construye y prueba cada cambio; la entrega continua mantiene el artefacto "
            "desplegable; el despliegue continuo lo envía automáticamente tras pasar las compuertas. Un pipeline "
            "debe ejecutar lint, pruebas, build, escaneos de dependencias y secretos, y luego desplegar a un "
            "entorno con health check. Si una compuerta falla, detente; no la saltes para ahorrar tiempo.\n\n"
            "Un contenedor empaqueta una aplicación con su runtime, lo que reduce fallos de 'funciona en mi "
            "máquina'. La infraestructura como código describe redes, bases de datos y permisos en archivos "
            "versionados. La observabilidad son registros, métricas y trazas que responden si el servicio está "
            "sano. Los secretos pertenecen a un almacén gestionado, nunca al repositorio. Un despliegue necesita "
            "plan de reversión, estrategia de migración y un dueño claro."
        ),
        concepts=[
            concept(
                "CI/CD",
                "CI/CD",
                "Automated build, test, and delivery/deployment of every change.",
                "Construcción, prueba y entrega/despliegue automatizados de cada cambio.",
            ),
            concept(
                "Container",
                "Contenedor",
                "An isolated package of an application and its runtime dependencies.",
                "Un paquete aislado de una aplicación y sus dependencias de runtime.",
            ),
            concept(
                "Observability",
                "Observabilidad",
                "Logs, metrics, and traces that explain the state of a running system.",
                "Registros, métricas y trazas que explican el estado de un sistema en ejecución.",
            ),
            concept(
                "Rollback",
                "Reversión",
                "Returning to the last known good version when a deployment fails.",
                "Volver a la última versión buena conocida cuando un despliegue falla.",
            ),
        ],
        examples=[
            example(
                "A minimum pipeline",
                "Un pipeline mínimo",
                "yaml",
                "stages: [lint, test, build, deploy]\nlint: run: ruff check academy_api tests\ntest: run: pytest\nbuild: run: npm run build\ndeploy:\n  when: manual\n  script: ./scripts/deploy.sh\n  environment: staging",
                "The deploy is a separate gate after the checks. A failed test stops the pipeline.",
                "El despliegue es una compuerta separada tras las comprobaciones. Una prueba fallida detiene el pipeline.",
            ),
            example(
                "Health before traffic",
                "Salud antes del tráfico",
                "text",
                "deploy new version -> /api/health 200? -> shift 10% traffic -> watch errors -> shift 100%\n                                 no -> rollback immediately",
                "A health check is necessary but not sufficient; watch error rate and latency too.",
                "Un health check es necesario pero no suficiente; vigila también la tasa de errores y la latencia.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "Name the gate",
                "Nombra la compuerta",
                "Each stage should answer one question: is it clean, correct, buildable, deployable, healthy? Pause and name the gate that blocks bad code.",
                "Cada etapa debe responder una pregunta: ¿está limpio, correcto, construible, desplegable, sano? Pausa y nombra la compuerta que bloquea código malo.",
            ),
            notebook(
                "Package the runtime",
                "Empaqueta el runtime",
                "A container includes the app and its dependencies, not the whole host. Continue when you can explain why that improves reproducibility.",
                "Un contenedor incluye la app y sus dependencias, no todo el host. Continúa cuando puedas explicar por qué mejora la reproducibilidad.",
            ),
            notebook(
                "Plan the undo",
                "Planifica el deshacer",
                "Before deploying, write the rollback command and the data migration reversal. Pause and name who can trigger it.",
                "Antes de desplegar, escribe el comando de reversión y la reversión de migración de datos. Pausa y nombra quién puede activarlo.",
            ),
        ],
        exercises=[
            exercise(
                "Design the stages for a small web app pipeline. Include lint, tests, build, image, deploy, and a health check.",
                "Diseña las etapas de un pipeline para una app web pequeña. Incluye lint, pruebas, build, imagen, despliegue y health check.",
                "Order matters: fast checks first, deployment last. Add a manual approval if the owner requires it.",
                "El orden importa: comprobaciones rápidas primero, despliegue al final. Añade aprobación manual si el dueño lo requiere.",
                "lint -> test -> build -> build image -> deploy staging -> health check -> manual production gate.",
                "lint -> test -> build -> construir imagen -> desplegar staging -> health check -> compuerta manual a producción.",
            ),
            exercise(
                "A deployment raises the error rate from 0.2% to 8%. State the first action and the signal you would inspect.",
                "Un despliegue eleva la tasa de error de 0.2% a 8%. Indica la primera acción y la señal que inspeccionarías.",
                "Stop the rollout and inspect errors by endpoint and version before changing code.",
                "Detén el despliegue e inspecciona errores por endpoint y versión antes de cambiar código.",
                "Roll back or pause traffic, then inspect logs and traces grouped by the new version.",
                "Revierte o pausa el tráfico y luego inspecciona registros y trazas agrupados por la nueva versión.",
            ),
        ],
        quiz_data=quiz(
            "What is the main purpose of continuous integration?",
            "¿Cuál es el propósito principal de la integración continua?",
            [("Build and test every change automatically", "Construir y probar cada cambio automáticamente"), ("Replace all code review", "Reemplazar toda revisión de código"), ("Store secrets in Git", "Guardar secretos en Git")],
            0,
            "Correct. CI gives fast, repeatable feedback on every change.",
            "Correcto. CI da retroalimentación rápida y repetible en cada cambio.",
            "Not quite. CI complements review; it does not replace it, and secrets never belong in Git.",
            "No exactamente. CI complementa la revisión; no la reemplaza, y los secretos nunca van en Git.",
        ),
        mistakes_en=[
            "Skipping tests to make a pipeline green.",
            "Storing credentials in environment files committed to Git.",
            "Deploying without a health check or rollback path.",
        ],
        mistakes_es=[
            "Saltar pruebas para poner el pipeline en verde.",
            "Guardar credenciales en archivos de entorno versionados.",
            "Desplegar sin health check ni camino de reversión.",
        ],
        tips_en=[
            "Keep the pipeline fast enough that people run it.",
            "Treat infrastructure changes like code changes.",
            "Practice a rollback before you need it.",
        ],
        tips_es=[
            "Mantén el pipeline lo bastante rápido para que se use.",
            "Trata los cambios de infraestructura como cambios de código.",
            "Practica una reversión antes de necesitarla.",
        ],
        review=[
            review_card(
                "What is infrastructure as code?",
                "¿Qué es la infraestructura como código?",
                "Describing servers, networks, and permissions in versioned files.",
                "Describir servidores, redes y permisos en archivos versionados.",
            ),
            review_card(
                "Why need a rollback?",
                "¿Por qué necesitar una reversión?",
                "A deployment can fail in ways tests did not predict; the last good version limits damage.",
                "Un despliegue puede fallar de formas que las pruebas no predijeron; la última versión buena limita el daño.",
            ),
        ],
    ),
    lesson(
        slug="capstone-projects",
        track_slug="bootcamp-day-7",
        day=7,
        position=3,
        minutes=45,
        title_en="Capstone: scope, build, test, and demo",
        title_es="Proyecto final: alcance, construcción, prueba y demostración",
        summary_en="Turn a broad idea into a small, honest, testable project with a clear demo.",
        summary_es="Convierte una idea amplia en un proyecto pequeño, honesto y comprobable con una demo clara.",
        objectives_en=[
            "Write a user story and a smallest useful version.",
            "Choose a stack and a data model you can explain.",
            "Plan tests, documentation, a demo, and a safety boundary.",
        ],
        objectives_es=[
            "Escribir una historia de usuario y la versión mínima útil.",
            "Elegir un stack y un modelo de datos que puedas explicar.",
            "Planificar pruebas, documentación, demo y un límite de seguridad.",
        ],
        explanation_en=(
            "A capstone succeeds by being small and complete, not large and unfinished. Start with one user "
            "and one job: 'a learner can open a lesson, answer a quiz, and see progress after reloading'. Write "
            "the smallest useful version and a list of explicit non-goals. Choose a stack you can explain line "
            "by line, and a data model with stable identifiers. If you cannot draw the flow from click to "
            "database to screen, the scope is still too vague.\n\n"
            "Plan tests at the level where risk lives: scoring logic, persistence, authorization, and one "
            "end-to-end journey. Document setup, the API contract, known limitations, and the provenance of "
            "reused work. A demo should show the real flow, including one failure case. Keep a safety boundary: "
            "never execute learner code on the host, never publish secrets, and never claim a scripted tutor is "
            "an LLM. Finish by recording what works, what does not, and what you would build next."
        ),
        explanation_es=(
            "Un proyecto final triunfa por ser pequeño y completo, no grande e inacabado. Empieza con un usuario "
            "y una tarea: 'un estudiante puede abrir una lección, responder un quiz y ver su progreso al "
            "recargar'. Escribe la versión mínima útil y una lista de no-objetivos explícitos. Elige un stack que "
            "puedas explicar línea por línea y un modelo de datos con identificadores estables. Si no puedes "
            "dibujar el flujo del clic a la base de datos y a la pantalla, el alcance sigue siendo vago.\n\n"
            "Planifica pruebas donde vive el riesgo: lógica de puntuación, persistencia, autorización y un viaje "
            "de extremo a extremo. Documenta instalación, contrato de API, limitaciones conocidas y procedencia "
            "del trabajo reutilizado. Una demo debe mostrar el flujo real, incluido un caso de fallo. Mantén un "
            "límite de seguridad: nunca ejecutes código del estudiante en el host, nunca publiques secretos y "
            "nunca afirmes que un tutor guionizado es un LLM. Termina registrando qué funciona, qué no y qué "
            "construirías después."
        ),
        concepts=[
            concept(
                "Minimum useful version",
                "Versión mínima útil",
                "The smallest end-to-end flow that delivers real value to one user.",
                "El flujo de extremo a extremo más pequeño que entrega valor real a un usuario.",
            ),
            concept(
                "Non-goal",
                "No-objetivo",
                "A feature deliberately excluded to protect focus and quality.",
                "Una función excluida deliberadamente para proteger el foco y la calidad.",
            ),
            concept(
                "Demo script",
                "Guion de demo",
                "A short, rehearsed path through the real product, including a failure case.",
                "Un camino corto y ensayado por el producto real, incluido un caso de fallo.",
            ),
            concept(
                "Provenance",
                "Procedencia",
                "The record of where reused code and content came from and what changed.",
                "El registro de dónde vino el código y contenido reutilizados y qué cambió.",
            ),
        ],
        examples=[
            example(
                "A scoped user story",
                "Una historia de usuario acotada",
                "text",
                "As a learner, I can open Day 1, read one explanation, answer the quiz,\nand reload the page to see the lesson marked complete.\nNon-goals: accounts, public deployment, code execution, video upload.",
                "The story names the actor, the action, and the observable result. Non-goals protect the deadline.",
                "La historia nombra el actor, la acción y el resultado observable. Los no-objetivos protegen la fecha.",
            ),
            example(
                "A demo outline",
                "Un esquema de demo",
                "text",
                "1. Open the bootcamp and choose Day 1\n2. Read the notebook chunk and pause the voice\n3. Reveal a hint, answer the quiz wrong, read feedback\n4. Answer correctly and show progress after reload\n5. Show one honest limitation",
                "A failure case and a limitation make the demo credible.",
                "Un caso de fallo y una limitación hacen creíble la demo.",
            ),
        ],
        notebook_chunks=[
            notebook(
                "One user, one job",
                "Un usuario, una tarea",
                "Write the actor, the action, and the observable result in one sentence. Pause and delete every feature that is not required for it.",
                "Escribe el actor, la acción y el resultado observable en una frase. Pausa y elimina toda función que no sea necesaria.",
            ),
            notebook(
                "Name the risk",
                "Nombra el riesgo",
                "The riskiest part is usually persistence, authorization, or an external integration. Continue when you can name the test that proves it.",
                "La parte más riesgosa suele ser persistencia, autorización o una integración externa. Continúa cuando puedas nombrar la prueba que lo demuestra.",
            ),
            notebook(
                "Rehearse the demo",
                "Ensaya la demo",
                "A demo is a test with a story. Include one failure and one limitation. Pause and write the exact clicks.",
                "Una demo es una prueba con una historia. Incluye un fallo y una limitación. Pausa y escribe los clics exactos.",
            ),
        ],
        exercises=[
            exercise(
                "Write a user story and three non-goals for a bilingual study planner with lessons, quizzes, and progress.",
                "Escribe una historia de usuario y tres no-objetivos para un planificador de estudio bilingüe con lecciones, quizzes y progreso.",
                "The story must be observable after a reload. Non-goals should remove tempting scope.",
                "La historia debe ser observable tras recargar. Los no-objetivos deben quitar alcance tentador.",
                "As a learner I can complete a lesson and see progress after reload. Non-goals: accounts, public deployment, code execution.",
                "Como estudiante puedo completar una lección y ver el progreso al recargar. No-objetivos: cuentas, despliegue público, ejecución de código.",
            ),
            exercise(
                "List the tests you would write for quiz scoring and progress persistence, including one negative case.",
                "Enumera las pruebas que escribirías para la puntuación de quiz y la persistencia de progreso, incluido un caso negativo.",
                "Cover correct, incorrect, unknown activity, duplicate completion, and reload.",
                "Cubre correcto, incorrecto, actividad desconocida, finalización duplicada y recarga.",
                "Correct answer marks complete; wrong answer keeps incomplete; unknown id returns 404; completing twice stays one row; reload shows completion.",
                "La respuesta correcta marca completo; la incorrecta mantiene incompleto; un id desconocido devuelve 404; completar dos veces deja una fila; recargar muestra la finalización.",
            ),
        ],
        quiz_data=quiz(
            "What is the best capstone scope?",
            "¿Cuál es el mejor alcance para un proyecto final?",
            [("One user and one complete end-to-end job", "Un usuario y una tarea completa de extremo a extremo"), ("Every feature you can imagine", "Todas las funciones que puedas imaginar"), ("Only a static screenshot", "Solo una captura estática")],
            0,
            "Correct. A small complete flow is demonstrable, testable, and explainable.",
            "Correcto. Un flujo pequeño y completo es demostrable, comprobable y explicable.",
            "Not quite. Unlimited scope usually produces an unfinished demo.",
            "No exactamente. El alcance ilimitado suele producir una demo inacabada.",
        ),
        mistakes_en=[
            "Adding accounts, payments, and AI before the core flow works.",
            "Testing only the happy path.",
            "Hiding limitations instead of documenting them.",
        ],
        mistakes_es=[
            "Añadir cuentas, pagos e IA antes de que funcione el flujo central.",
            "Probar solo el camino feliz.",
            "Ocultar limitaciones en lugar de documentarlas.",
        ],
        tips_en=[
            "Cut scope until every remaining feature can be demoed.",
            "Write the README before the last week.",
            "Keep one failing case in the demo to show honesty.",
        ],
        tips_es=[
            "Recorta alcance hasta que cada función restante se pueda demostrar.",
            "Escribe el README antes de la última semana.",
            "Mantén un caso de fallo en la demo para mostrar honestidad.",
        ],
        review=[
            review_card(
                "What is a minimum useful version?",
                "¿Qué es una versión mínima útil?",
                "The smallest end-to-end flow that delivers real value to one user.",
                "El flujo de extremo a extremo más pequeño que entrega valor real a un usuario.",
            ),
            review_card(
                "Why include a failure in the demo?",
                "¿Por qué incluir un fallo en la demo?",
                "It shows the system handles real conditions and builds trust.",
                "Muestra que el sistema maneja condiciones reales y genera confianza.",
            ),
        ],
    ),
]
