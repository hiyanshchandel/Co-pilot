from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent.parent / "data" / "docs"


def load_documents() -> str:
    parts = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        parts.append(f'<document name="{path.name}">\n{text}\n</document>')
    return "\n\n".join(parts)