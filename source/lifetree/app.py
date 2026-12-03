"""Lokale Life-Tree-Maske für einfache Personendaten."""

import os
import secrets

import psycopg
from flask import Flask, abort, redirect, render_template_string, request, session, url_for


app = Flask(__name__)
app.config.update(
    SECRET_KEY=secrets.token_hex(32),
    SESSION_COOKIE_SAMESITE="Lax",
    MAX_CONTENT_LENGTH=16 * 1024,
)

PAGE = """
<!doctype html>
<html lang="de">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Personen – Life Tree</title>
    <style>
        body { max-width: 38rem; margin: 3rem auto; padding: 0 1rem; font: 1rem/1.5 system-ui; }
        form { display: grid; gap: .5rem; max-width: 24rem; }
        input, button { font: inherit; padding: .5rem; }
        button { justify-self: start; }
        [role=alert] { color: #a12020; }
    </style>
</head>
<body>
    <main>
        <h1>Personen</h1>
        {% if error %}<p role="alert">{{ error }}</p>{% endif %}
        <form method="post" action="{{ url_for('index') }}">
            <input type="hidden" name="csrf_token" value="{{ csrf_token }}">
            <label for="name">Name</label>
            <input id="name" name="name" value="{{ name }}" required>
            <button type="submit">Speichern</button>
        </form>

        <h2>Gespeicherte Personen</h2>
        {% if names %}
            <ul>{% for person_name in names %}<li>{{ person_name }}</li>{% endfor %}</ul>
        {% else %}
            <p>Es sind noch keine Personen erfasst.</p>
        {% endif %}
    </main>
</body>
</html>
"""


def connect_db():
    return psycopg.connect(
        host=os.environ.get("PGHOST", "127.0.0.1"),
        port=os.environ.get("PGPORT", "5432"),
        dbname=os.environ.get("PGDATABASE", "lifetree"),
        user=os.environ.get("PGUSER", "lifetree_app"),
        connect_timeout=5,
    )


@app.route("/", methods=["GET", "POST"])
def index():
    csrf_token = session.get("csrf_token")
    name = ""
    error = None

    if request.method == "POST":
        submitted = request.form.get("csrf_token", "")
        if csrf_token is None or not secrets.compare_digest(
            csrf_token.encode(), submitted.encode()
        ):
            abort(400, description="Bitte lade das Formular neu.")

        name = request.form.get("name", "").strip()
        if name and "\0" not in name:
            with connect_db() as db:
                db.execute("INSERT INTO public.person (name) VALUES (%s)", (name,))
            return redirect(url_for("index"), code=303)
        error = "Bitte gib einen gültigen Namen ein."

    if csrf_token is None:
        csrf_token = secrets.token_urlsafe(32)
        session["csrf_token"] = csrf_token

    with connect_db() as db:
        rows = db.execute("SELECT name FROM public.person ORDER BY name, id").fetchall()

    return render_template_string(
        PAGE, names=[row[0] for row in rows], csrf_token=csrf_token, name=name, error=error
    ), 400 if error else 200


@app.errorhandler(psycopg.Error)
def database_error(error):
    app.logger.warning("PostgreSQL-Anfrage fehlgeschlagen (SQLSTATE %s).", error.sqlstate)
    return "PostgreSQL ist gerade nicht erreichbar oder die Tabelle ist nicht verfügbar.", 503
