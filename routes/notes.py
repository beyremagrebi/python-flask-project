from flask import Blueprint, render_template, request, redirect, url_for
from extensions import db
from models.note import Note
from models.student import Student
from models.module import Module

note_bp = Blueprint('note_bp', __name__, url_prefix='/notes')

@note_bp.route("/")
def list_notes():
    notes = Note.query.all()
    return render_template("notes.html", notes=notes)

@note_bp.route("/add-note", methods=["GET", "POST"])
def add_note():
    students = Student.query.all()
    modules = Module.query.all()
    if request.method == "POST":
        student_id = request.form.get("student_id")
        module_id = request.form.get("module_id")
        score = request.form.get("grade")
        new_note = Note(student_id=student_id, module_id=module_id, score=score)
        db.session.add(new_note)
        db.session.commit()
        return redirect(url_for("note_bp.list_notes"))
    return render_template("add_note.html", students=students, modules=modules)

