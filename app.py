import re
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, abort, render_template, request

from index_docs import DATABASE


def retrieve(db, query):
    terms = re.findall(r"[^\W_]+", query)[:6]
    if not terms:
        return []
    expression = " AND ".join(f'"{term}"' for term in terms)
    return db.execute(
        """SELECT slug, title, paragraph, body FROM fragments
           WHERE fragments MATCH ? ORDER BY bm25(fragments), rowid LIMIT 3""",
        (expression,),
    ).fetchall()


def create_app(database=DATABASE):
    database = Path(database).resolve()
    if not database.is_file():
        raise RuntimeError("Index missing. Run python index_docs.py first.")
    app = Flask(__name__)

    def connect():
        db = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
        db.row_factory = sqlite3.Row
        return db

    @app.get("/")
    def search():
        query = request.args.get("q", "")[:160].strip()
        with closing(connect()) as db:
            hits = retrieve(db, query) if query else []
        return render_template("search.html", query=query, hits=hits)

    @app.get("/sources/<slug>")
    def source(slug):
        with closing(connect()) as db:
            paragraphs = db.execute(
                """SELECT title, paragraph, body FROM fragments
                   WHERE slug = ? ORDER BY paragraph""",
                (slug,),
            ).fetchall()
        if not paragraphs:
            abort(404)
        return render_template(
            "source.html", title=paragraphs[0]["title"], paragraphs=paragraphs
        )

    return app
