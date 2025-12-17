from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models.user import User
from flask_login import login_user, logout_user, login_required, current_user
import os
from werkzeug.utils import secure_filename

auth_bp = Blueprint('auth_bp', __name__, url_prefix='/auth')

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.args.get('logged_out') == '1':
        flash("Vous avez été déconnecté", "success")
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard_bp.dashboard"))
        else:
            flash("Email ou mot de passe incorrect", "danger")
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role", "user")  # Default to 'user'
        print(f"Register attempt: username={username}, email={email}, password={password}")
        if User.query.filter_by(email=email).first():
            print("Email already used")
            flash("Email déjà utilisé", "danger")
        elif User.query.filter_by(username=username).first():
            print("Username already used")
            flash("Nom d'utilisateur déjà utilisé", "danger")
        else:
            user = User(username=username, email=email, role=role)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            print(f"User registered: {user}")
            flash("Inscription réussie", "success")
            return redirect(url_for("auth_bp.login"))
    return render_template("register.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth_bp.login", logged_out=1))

@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        current_user.username = request.form.get("username")
        current_user.email = request.form.get("email")
        photo = request.files.get("photo")
        if photo and photo.filename:
            filename = secure_filename(photo.filename)
            upload_folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            photo.save(os.path.join(upload_folder, filename))
            current_user.profile_photo = filename
        db.session.commit()
        flash("Profil mis à jour", "success")
        return redirect(url_for("auth_bp.profile"))
    return render_template("profile.html", user=current_user)
