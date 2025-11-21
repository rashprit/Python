<!-- Repository: small temperature conversion scripts -->
# Copilot instructions for this repo

Purpose: help AI coding agents be immediately productive working on this tiny repo.

- **Big Picture:** This repository currently contains two small Python scripts for temperature conversion: `temprature` (no extension) and `Untitled-1.py`. There is no package structure, no external dependencies, and no CI. Agents should treat this as a small utility project where changes should be minimal and clearly explained.

- **Key files:**
  - `temprature` — main user-facing script (reads Celsius input, prints Fahrenheit). Keep behavior intact when refactoring.
  - `Untitled-1.py` — a draft with syntax errors and spelling inconsistencies. Use it as an example when fixing typos or error handling.

- **How to run locally (Windows PowerShell):**
  - Run the scripts directly with the workspace Python, for example:
    - `python .\\temprature`
    - `python .\\Untitled-1.py`
  - There is no build step.

- **Project-specific conventions & patterns:**
  - Filename conventions are inconsistent: do not rename files without asking the repo owner. If you propose renames (e.g., `temprature` -> `temperature.py`), include a short rationale and a migration plan (update README, update any callers).
  - Prefer explicit `.py` extensions when adding new scripts or modules.
  - Preserve the simple CLI behavior (prompt, parse numeric input, print result) unless user asks for a different interface (API, GUI, etc.).

- **Common issues to expect and fix (concrete examples):**
  - Spelling: `temprature` is misspelled throughout. When fixing, show diffs and check for references.
  - Input parsing: scripts currently use `int()` or `float()` without robust validation — add `try/except` around parsing and keep messages user-friendly.
  - `Untitled-1.py` contains a missing parenthesis and inconsistent prompt text — fix syntax first, then normalize prompts.

- **Suggested small tasks for an agent (examples):**
  - Fix `Untitled-1.py` syntax errors and make its behavior match `temprature` output (use `float()` and handle ValueError).
  - Add `temperature.py` as a clean, well-named version; keep `temprature` as-is or add a short redirect comment pointing at the new file (ask before removing files).
  - Add a minimal `README.md` describing how to run the script and what it does.
  - Add a simple test file `tests/test_temperature.py` with 2–3 unit tests using `pytest`.

- **Agent behavior rules (must follow):**
  - Minimize disruption: avoid large refactors or renames without explicit user approval.
  - When changing file names, add compatibility notes and keep the original file for at least one commit unless the user approves removal.
  - Run and verify runnable changes locally when possible; include the exact PowerShell command used and the observed output in your commit message or PR description.
  - Explain every change in a concise commit message and include a brief rationale in PR descriptions.

- **What *not* to assume:**
  - Do not assume there is a specific Python version beyond the user's environment; prefer code compatible with Python 3.8+.
  - Do not assume tests or CI will run automatically—add them only after confirming the user's intent.

If anything is unclear (desired file names, whether to convert scripts into a package, or preferred test framework), ask the repository owner before making sweeping changes.

Feedback request: Please tell me which changes you want me to start with—fix `Untitled-1.py`, create a cleaned `temperature.py`, or add a README/tests?
