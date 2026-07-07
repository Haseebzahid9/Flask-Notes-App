import os
import sqlite3
from datetime import datetime

from flask import (
    Flask,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    url_for,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-key"
app.config["DATABASE"] = os.path.join(app.root_path, "database.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    db.commit()


with app.app_context():
    init_db()


def fetch_notes(search_query=None):
    db = get_db()
    if search_query:
        return db.execute(
            "SELECT * FROM notes WHERE title LIKE ? ORDER BY id DESC",
            (f"%{search_query}%",),
        ).fetchall()
    return db.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()


def create_note(title, content):
    db = get_db()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db.execute(
        "INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)",
        (title, content, created_at),
    )
    db.commit()


def update_note(note_id, title, content):
    db = get_db()
    db.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (title, content, note_id),
    )
    db.commit()


def delete_note(note_id):
    db = get_db()
    db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    db.commit()


def get_note_or_404(note_id):
    note = get_db().execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    if note is None:
        abort(404)
    return note


@app.route("/")
def index():
    notes = fetch_notes()
    return render_template(
        "index.html",
        notes=notes,
        search_query="",
        total_notes=len(notes),
    )


@app.route("/add", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.", "danger")
            return render_template("add.html", title=title, content=content)

        try:
            create_note(title, content)
            flash("Note added successfully.", "success")
            return redirect(url_for("index"))
        except sqlite3.Error:
            flash("A database error occurred while saving the note.", "danger")
            return render_template("add.html", title=title, content=content)

    return render_template("add.html")


@app.route("/edit/<int:note_id>", methods=["GET", "POST"])
def edit_note(note_id):
    note = get_note_or_404(note_id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Title and content are required.", "danger")
            return render_template("edit.html", note=note, title=title, content=content)

        try:
            update_note(note_id, title, content)
            flash("Note updated successfully.", "success")
            return redirect(url_for("index"))
        except sqlite3.Error:
            flash("A database error occurred while updating the note.", "danger")
            return render_template("edit.html", note=note, title=title, content=content)

    return render_template("edit.html", note=note)


@app.route("/delete/<int:note_id>", methods=["POST"])
def delete_note_route(note_id):
    note = get_note_or_404(note_id)

    try:
        delete_note(note_id)
        flash("Note deleted successfully.", "success")
    except sqlite3.Error:
        flash("A database error occurred while deleting the note.", "danger")

    return redirect(url_for("index"))


@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "POST":
        query = request.form.get("query", "").strip()
    else:
        query = request.args.get("query", "").strip()

    notes = fetch_notes(query) if query else fetch_notes()

    if query and not notes:
        flash("No notes matched your search.", "warning")

    return render_template(
        "index.html",
        notes=notes,
        search_query=query,
        total_notes=len(notes),
    )


@app.errorhandler(404)
def page_not_found(error):
    return (
        "<h1 class='text-center mt-5'>404 - Page Not Found</h1>"
        "<p class='text-center'>The page you requested does not exist.</p>",
        404,
    )


@app.errorhandler(sqlite3.Error)
def database_error(error):
    flash("A database error occurred. Please try again later.", "danger")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
