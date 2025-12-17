# Dans routes/dashboard.py
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models.student import Student
from models.module import Module
from models.note import Note
from models.notification import Notification
from extensions import db
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard_bp', __name__, url_prefix="/dashboard")

@dashboard_bp.route("/")
@login_required
def dashboard():
    total_students = Student.query.count()
    total_modules = Module.query.count()
    total_notes = Note.query.count()

    # Calculate average grades
    avg_notes = db.session.query(func.avg(Note.score)).scalar()
    avg_notes = round(avg_notes, 2) if avg_notes else 0

    # Get recent notifications for the user
    notifications = Notification.query.filter_by(user_id=current_user.id, seen=False).limit(5).all()

    return render_template("dashboard.html", total_students=total_students, total_modules=total_modules, total_notes=total_notes, avg_notes=avg_notes, notifications=notifications)
