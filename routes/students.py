from flask import Blueprint, render_template, request, redirect, url_for, current_app
from extensions import db
from models.student import Student
from werkzeug.utils import secure_filename
import os

student_bp = Blueprint('student_bp', __name__, url_prefix='/students')

@student_bp.route("/")
def list_students():
    students = Student.query.all()
    return render_template("students.html", students=students)

@student_bp.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        level = request.form.get("level")
        new_student = Student(name=name, email=email ,level=level)
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for("student_bp.list_students"))
    return render_template("add_student.html")

@student_bp.route("/search")
def search_students():
    query = request.args.get("q", "")
    level = request.args.get("level", "")
    students_query = Student.query
    if query:
        students_query = students_query.filter(Student.name.contains(query))
    if level:
        students_query = students_query.filter(Student.level == level)
    students = students_query.all()
    return render_template("students.html", students=students)

@student_bp.route("/upload/<int:student_id>", methods=["GET", "POST"])
def upload_file(student_id):
    student = Student.query.get_or_404(student_id)
    if request.method == "POST":
        file = request.files.get('file')
        if file:
            filename = secure_filename(file.filename)
            upload_folder = current_app.config.get('UPLOADED_PHOTOS_DEST', 'static/uploads')
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)
            file_path = os.path.join(upload_folder, filename)
            file.save(file_path)
            student.photo = filename
            db.session.commit()
            return redirect(url_for('student_bp.list_students'))
    return render_template("upload.html", student=student)
