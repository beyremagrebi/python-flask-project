from flask import Blueprint, jsonify, request
from models.student import Student, db
from models.module import Module
from models.note import Note

api_bp = Blueprint("api_bp", __name__, url_prefix="/api")

# ----- Étudiants -----
@api_bp.route("/students", methods=["GET"])
def get_students():
    students = Student.query.all()
    data = []
    for s in students:
        data.append({
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "level": s.level
        })
    return jsonify(data)

@api_bp.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    s = Student.query.get(student_id)
    if not s:
        return jsonify({"error": "Étudiant non trouvé"}), 404
    return jsonify({
        "id": s.id,
        "name": s.name,
        "email": s.email,
        "level": s.level
    })

# ----- Modules -----
@api_bp.route("/modules", methods=["GET"])
def get_modules():
    modules = Module.query.all()
    data = [{"id": m.id, "name": m.name, "code": m.code, "teacher": m.teacher} for m in modules]
    return jsonify(data)

@api_bp.route("/modules/<int:module_id>", methods=["GET"])
def get_module(module_id):
    m = Module.query.get(module_id)
    if not m:
        return jsonify({"error": "Module non trouvé"}), 404
    return jsonify({
        "id": m.id,
        "name": m.name,
        "code": m.code,
        "teacher": m.teacher
    })

# ----- Notes -----
@api_bp.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.all()
    data = []
    for n in notes:
        data.append({
            "id": n.id,
            "student_id": n.student_id,
            "module_id": n.module_id,
            "score": n.score
        })
    return jsonify(data)

@api_bp.route("/notes/<int:note_id>", methods=["GET"])
def get_note(note_id):
    n = Note.query.get(note_id)
    if not n:
        return jsonify({"error": "Note non trouvée"}), 404
    return jsonify({
        "id": n.id,
        "student_id": n.student_id,
        "module_id": n.module_id,
        "score": n.score
    })

# ----- Ajouter une note via API -----
@api_bp.route("/notes", methods=["POST"])
@login_required
def add_note():
    data = request.get_json()
    student_id = data.get("student_id")
    module_id = data.get("module_id")
    score = data.get("score")
    if not all([student_id, module_id, score]):
        return jsonify({"error": "Données manquantes"}), 400
    note = Note(student_id=student_id, module_id=module_id, score=score)
    db.session.add(note)
    db.session.commit()
    return jsonify({"message": "Note ajoutée", "id": note.id}), 201

# ----- Notifications -----
@api_bp.route("/notifications", methods=["GET"])
@login_required
def get_notifications():
    notifications = current_user.notifications.all()
    data = [{"id": n.id, "message": n.message, "seen": n.seen} for n in notifications]
    return jsonify(data)

@api_bp.route("/notifications", methods=["POST"])
@login_required
def add_notification():
    data = request.get_json()
    message = data.get("message")
    if not message:
        return jsonify({"error": "Message manquant"}), 400
    notif = Notification(user_id=current_user.id, message=message)
    db.session.add(notif)
    db.session.commit()
    return jsonify({"message": "Notification ajoutée", "id": notif.id}), 201
