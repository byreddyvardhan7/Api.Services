from pathlib import Path

GUIDE_FILE = Path(
    "data/it_operations_guide.md"
)


def search_it_guide(question):
    if not GUIDE_FILE.exists():
        return "Guide Not Found"

    return GUIDE_FILE.read_text(
        encoding="utf-8"
    )