import ollama
import os
from pathlib import Path

# File types to include
INCLUDE_EXTENSIONS = {".py", ".js", ".ts", ".go", ".rs", ".java", ".cpp", ".c", ".rb"}

def load_codebase(folder: str, max_chars: int = 80000) -> str:
    """Load code files from a folder into a single string with file headers."""
    chunks = []
    total = 0
    
    for path in sorted(Path(folder).rglob("*")):
        if path.suffix not in INCLUDE_EXTENSIONS:
            continue
        if any(part.startswith(".") or part in ("node_modules", "__pycache__", "venv") 
               for part in path.parts):
            continue
        
        try:
            content = path.read_text(encoding="utf-8", errors="ignore")
            chunk = f"\n\n--- FILE: {path} ---\n{content}"
            if total + len(chunk) > max_chars:
                chunks.append("\n\n[Additional files truncated due to size limit]")
                break
            chunks.append(chunk)
            total += len(chunk)
        except Exception:
            continue
    
    return "".join(chunks)

def ask_about_code(codebase: str, question: str) -> str:
    response = ollama.chat(
        model="gemma3:4b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert code reviewer. Answer questions about the "
                    "codebase below. Reference specific file names, function names, "
                    "and line patterns when relevant. Be concrete.\n\n"
                    f"CODEBASE:\n{codebase}"
                )
            },
            {"role": "user", "content": question}
        ]
    )
    return response["message"]["content"]

if __name__ == "__main__":
    folder = input("Path to code folder: ").strip()
    print("Loading codebase...")
    code = load_codebase(folder)
    print(f"Loaded ~{len(code):,} characters of code\n")

    while True:
        q = input("Question (or 'quit'): ").strip()
        if q.lower() == "quit":
            break
        print("\n" + ask_about_code(code, q) + "\n")