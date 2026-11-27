# Design system

## Concept

Ringo AI Academy is a living learning map. A connected curriculum ribbon is the
memorable element; the surrounding interface stays calm so learners can focus.

## Tokens

- Paper: `#f4f7f5`
- Ink: `#14213d`
- Cobalt: `#284b9b`
- Coral: `#ff6b4a`
- Mint: `#35c6a2`
- Night: `#10192b`

Headings use Fraunces Variable to suggest curiosity and depth. Interface text
uses Manrope Variable for clarity at small sizes. Text columns stay below 80
characters. Motion is limited to the route indicator and state changes, and is
disabled when `prefers-reduced-motion` is active.

## Layout

```text
+----------------+-------------------------------+--------------------+
| Learning route | Current activity              | Tutor              |
| connected      | explanation / quiz / action   | conversation       |
| language nodes | dashboard evidence below      | study plan below   |
+----------------+-------------------------------+--------------------+
```

On phones the curriculum becomes a horizontal rail and the tutor follows the
activity. All controls remain keyboard reachable and retain visible focus.
