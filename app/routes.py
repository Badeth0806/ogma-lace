from flask import Blueprint, render_template, request, redirect, url_for, flash
from .decorators import login_required, role_required
from .models import db, User, Task

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    return render_template("home.html")

@bp.route("/dashboard")
@login_required
def dashboard():
    tasks = Task.query.all()
    return render_template("dashboard.html", tasks=tasks)

@bp.route("/admin")
@login_required
@role_required("admin")
def admin_area():
    return render_template("admin/admin.html")

@bp.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        name = request.form["name"]
        status = request.form["status"]
        new_task = Task(name=name, status=status)
        db.session.add(new_task)
        db.session.commit()
        flash("Task added successfully!")
        return redirect(url_for("main.dashboard"))
    return render_template("add.html")

@bp.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):
    task = Task.query.get_or_404(id)
    if request.method == "POST":
        task.name = request.form["name"]
        task.status = request.form["status"]
        db.session.commit()
        flash("Task updated successfully!")
        return redirect(url_for("main.dashboard"))
    return render_template("edit.html", task=task)

@bp.route("/delete/<int:id>")
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    flash("Task deleted successfully!")
    return redirect(url_for("main.dashboard"))
