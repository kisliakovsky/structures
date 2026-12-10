# AGENTS.md

Rules for agents working in this repository.

## Stack and layout

- Python **3.12+**, build with **uv** + hatchling (`pyproject.toml`).
- Library code lives in `src/structures/`; imports look like `from structures...`.
- Tests live in `tests/`; run with `uv run pytest tests/ -v`.
- Linting: ruff, mypy, pre-commit. Do not commit with `--no-verify`.

## Object-oriented style

Prefer object-oriented design throughout the library and examples:

- Define contracts with ABC/interfaces; keep implementations small and single-purpose.
- Prefer composition over procedural helpers and bare functions that share mutable state.
- Encapsulate state in `__`-prefixed fields; expose behavior, not internals.
- Use polymorphism instead of type switches / `isinstance` branching in domain logic.
- Model application examples (validation, packet processors, and similar) as objects, not scripts.
- Prefer decorators/wrappers that add behavior (logging, I/O, metrics) around an existing object of the same contract instead of scattering side effects through core logic.
- **Tell, don't ask.** Ask an object a question about itself instead of pulling out its state and deciding outside. Prefer `node.has_left_child(child)` over `node.has_left_child() and node.left_child() == child`.

Example:

```python
# bad — caller inspects foreign state
if parent.has_left_child() and parent.left_child() == node:
    parent.bind_left_child(child)

# good — object answers the question
if parent.has_left_child(node):
    parent.bind_left_child(child)
```

## Control flow

- **One `return` per method/function.** Do not use early returns or multiple exit points: they create temporal coupling and make the order of side effects harder to follow.
- Assign the result to a local variable and return once at the end.
- `break` / `continue` in loops are fine when they do not stand in for a second `return`.

Example:

```python
# bad
def get(self, key):
    for entry_key, entry_value in self.__bucket(key):
        if entry_key == key:
            return entry_value
    return None

# good
def get(self, key):
    value = None
    for entry_key, entry_value in self.__bucket(key):
        if entry_key == key:
            value = entry_value
            break
    return value
```

## Making changes

- Change only what the task needs; no drive-by refactors.
- Add a regression test for every logic fix.
- Commit messages: English, matching the repository style.
- PR titles: English, imperative verb first — `Fix`, `Allow`, `Introduce`, etc.
- PR bodies: Russian, unless asked otherwise.
- Do not commit secrets, `.env` files, or cache artifacts.

## Checks before handing off

```bash
uv run pytest tests/ -v
uv run pre-commit run --files <changed-files>
```
