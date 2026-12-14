import re
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
DATABASE = ROOT / "index.sqlite3"

SCHEMA = """
CREATE VIRTUAL TABLE IF NOT EXISTS fragments USING fts5(
    slug UNINDEXED, title UNINDEXED, paragraph UNINDEXED, body,
    tokenize='unicode61 remove_diacritics 2'
)
"""


def build_index(database=DATABASE, docs=DOCS):
    rows = []
    for path in sorted(docs.glob("*.md")):
        heading, *paragraphs = re.split(
            r"\n[ \t]*\n(?:[ \t]*\n)*", path.read_text(encoding="utf-8").strip()
        )
        if not re.fullmatch(r"# [^\n]+", heading) or not paragraphs:
            raise ValueError(f"{path.name}: expected an H1 followed by paragraphs.")
        title = heading[2:].strip()
        for number, body in enumerate(paragraphs, start=1):
            rows.append((path.stem, title, number, body.strip()))
    if not rows:
        raise ValueError(f"No Markdown paragraphs found in {docs}.")
    with closing(sqlite3.connect(database)) as db, db:
        db.execute("BEGIN")
        db.execute(SCHEMA)
        db.execute("DELETE FROM fragments")
        db.executemany(
            "INSERT INTO fragments (slug, title, paragraph, body) VALUES (?, ?, ?, ?)",
            rows,
        )
    return len(rows)


if __name__ == "__main__":
    print(f"Indexed {build_index()} paragraphs.")
