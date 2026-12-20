
from functools import wraps

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.models import get_db


main = Blueprint("main", __name__)


# =====================================
# PROTECTION DES PAGES
# =====================================

def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("main.login"))

        return view(*args, **kwargs)

    return wrapped_view


# =====================================
# DASHBOARD
# =====================================

@main.route("/")
@login_required
def home():

    connection = get_db()

    tasks = connection.execute(
        """
        SELECT * FROM tasks
        WHERE user_id = ?
        ORDER BY created_at DESC
        """,
        (session["user_id"],)
    ).fetchall()

    connection.close()

    total = len(tasks)

    in_progress = sum(
        1 for task in tasks
        if task["status"] == "En cours"
    )

    completed = sum(
        1 for task in tasks
        if task["status"] == "Terminée"
    )

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        in_progress=in_progress,
        completed=completed
    )


# =====================================
# INSCRIPTION
# =====================================

@main.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if (
            not username
            or not email
            or len(username) > 50
            or len(email) > 120
            or len(password) < 12
        ):
            return "Informations invalides.", 400

        connection = get_db()

        try:

            connection.execute(
                """
                INSERT INTO users
                (username, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (
                    username,
                    email,
                    generate_password_hash(password)
                )
            )

            connection.commit()

        except Exception:

            connection.rollback()
            return "Nom d'utilisateur ou email déjà utilisé.", 409

        finally:
            connection.close()

        return redirect(url_for("main.login"))

    return render_template("register.html")


# =====================================
# CONNEXION
# =====================================

@main.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        connection = get_db()

        user = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        connection.close()

        if user and check_password_hash(
            user["password_hash"], password
        ):

            session.clear()

            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            return redirect(url_for("main.home"))

        return "Email ou mot de passe incorrect.", 401

    return render_template("login.html")


# =====================================
# DECONNEXION
# =====================================

@main.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    return redirect(url_for("main.login"))


# =====================================
# AJOUT D'UNE TACHE
# =====================================

@main.route("/tasks/add", methods=["POST"])
@login_required
def add_task():

    title = request.form.get("title", "").strip()
    description = request.form.get("description", "").strip()
    priority = request.form.get("priority", "Moyenne")

    if not title or len(title) > 150 or len(description) > 1000:
        return "Données invalides.", 400

    if priority not in ("Basse", "Moyenne", "Haute"):
        priority = "Moyenne"

    connection = get_db()

    connection.execute(
        """
        INSERT INTO tasks
        (title, description, priority, user_id)
        VALUES (?, ?, ?, ?)
        """,
        (
            title,
            description,
            priority,
            session["user_id"]
        )
    )

    connection.commit()
    connection.close()

    return redirect(url_for("main.home"))


# =====================================
# MODIFICATION DU STATUT
# =====================================

@main.route("/tasks/<int:task_id>/status", methods=["POST"])
@login_required
def update_task_status(task_id):

    status = request.form.get("status")

    if status not in ("En cours", "Terminée"):
        return "Statut invalide.", 400

    connection = get_db()

    connection.execute(
        """
        UPDATE tasks
        SET status = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            status,
            task_id,
            session["user_id"]
        )
    )

    connection.commit()
    connection.close()

    return redirect(url_for("main.home"))


# =====================================
# SUPPRESSION D'UNE TACHE
# =====================================

@main.route("/tasks/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id):

    connection = get_db()

    connection.execute(
        """
        DELETE FROM tasks
        WHERE id = ? AND user_id = ?
        """,
        (
            task_id,
            session["user_id"]
        )
    )

    connection.commit()
    connection.close()

    return redirect(url_for("main.home"))
