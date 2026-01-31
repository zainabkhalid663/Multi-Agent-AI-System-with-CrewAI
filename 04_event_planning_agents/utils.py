# Add your utilities or helper functions to this file.

# utils.py
import os
from dotenv import load_dotenv

def load_env():
    load_dotenv()

def get_openai_api_key():
    load_env()
    return os.getenv("OPENAI_API_KEY")

def get_serper_api_key():
    load_env()
    return os.getenv("SERPER_API_KEY")


# Pretty-print long text (wrap at 80 chars)
def pretty_print_result(result: str) -> str:
    lines = []

    for line in result.split("\n"):
        if len(line) <= 80:
            lines.append(line)
            continue

        words = line.split(" ")
        current = ""

        for word in words:
            if len(current) + len(word) + 1 > 80:
                lines.append(current)
                current = word
            else:
                current = word if not current else f"{current} {word}"

        if current:
            lines.append(current)

    return "\n".join(lines)
