from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from extensions import db
from models.notification import Notification

notification_bp = Blueprint('notification_bp', __name__, url_prefix='/notifications')

@notification_bp.route("/")
@login_required
def list_notifications():
    notifications = current_user.notifications
    return render_template("notifications.html", notifications=notifications)

@notification_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_notification():
    if request.method == "POST":
        message = request.form.get("message")
        new_notif = Notification(user_id=current_user.id, message=message)
        db.session.add(new_notif)
        db.session.commit()
        return redirect(url_for("notification_bp.list_notifications"))
    return render_template("add_notification.html")

@notification_bp.route("/mark_seen/<int:notif_id>")
@login_required
def mark_seen(notif_id):
    notif = Notification.query.get_or_404(notif_id)
    if notif.user_id == current_user.id:
        notif.mark_as_seen()
    return redirect(url_for("notification_bp.list_notifications"))
