# Codebase Explainer

This repository contains a small Python utility (`codeBaseExplainer.py`) that loads a source code
folder and lets you ask natural-language questions about the contents. It uses the [Ollama](https://ollama.com/)
chat API with a code-reviewing prompt.

## What the code does

- Walks a directory recursively and reads files with certain extensions
  (`.py`, `.js`, `.ts`, `.go`, `.rs`, `.java`, `.cpp`, `.c`, `.rb`).
- Skips hidden directories and common virtual environment or dependency directories
  (`node_modules`, `__pycache__`, `venv`).
- Concatenates file contents into a single string, inserting headers indicating
  each file path. Stops if a character limit (80 000 by default) is reached.
- Sends the combined code to an Ollama chat model (`gemma3:4b`) with a system
  prompt that tells the model to act as an expert code reviewer.
- Prompts the user for questions and prints model answers until the user types
  `quit`.

## Installation

1. **Python**: Python 3.8 or newer is required. Install from [python.org](https://python.org)
   or via your package manager.

2. **Create a virtual environment** (recommended):
   ```bash
   cd Local-CodeBase-Explainer
   python -m venv .venv
   source .venv/Scripts/activate    # Windows PowerShell
   ```

3. **Install dependencies**:
   ```bash
   pip install ollama
   ```

   You may need to install `ollama` CLI and have a running Ollama server or
   account; refer to the [Ollama documentation](https://ollama.com/docs) for setup.

4. **Configure Ollama**: Ensure your environment has access to the Ollama service
   (via `OLLAMA_API_KEY`, local Unix socket, etc.) as described in the Ollama docs.

## Usage

From the workspace root, run:

```bash
python codeBaseExplainer.py
```

1. When prompted, enter the path to the folder containing the code you want
   to inspect. This can be `.` for the current directory.
2. Wait while the script loads the codebase.
3. Type questions about the code (e.g. "What does `load_codebase` do?").
   The model will respond with concrete answers citing file names, functions,
   etc.
4. Enter `quit` to exit the interactive loop.

### Example

```text
Path to code folder: ../some/project
Loading codebase...
Loaded ~12,345 characters of code

Question (or 'quit'): which files define a `main` function?
...response from model...

Question (or 'quit'): quit
```

## Customization

- Modify `INCLUDE_EXTENSIONS` in `codeBaseExplainer.py` to include additional
  file types.
- Adjust `max_chars` when calling `load_codebase` if you need to process larger
  codebases (beware of API limits).
- Change the prompt or model name in `ask_about_code` to use a different
  behavior or engine.

## License

This is a simple example script with no specified license. Use as you like.

---

> 📝 *Note:* The effectiveness of answers depends on the capabilities of the
> chosen Ollama model and the amount of code you provide.
