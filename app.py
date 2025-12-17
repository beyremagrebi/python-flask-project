import os
from flask import Flask, redirect, url_for
from extensions import db, login_manager, admin, csrf

# -------------------------
# Création du dossier instance si nécessaire
# -------------------------
instance_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'instance')
if not os.path.exists(instance_path):
    os.makedirs(instance_path)

# -------------------------
# Création de l'application
# -------------------------
app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey123'

# Utilisation du chemin absolu pour la DB
db_path = os.path.join(instance_path, 'app.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# -------------------------
# Initialisation des extensions
# -------------------------
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'auth_bp.login'

# -------------------------
# Import des modèles
# -------------------------
from models.user import User
from models.student import Student
from models.module import Module
from models.note import Note
from models.notification import Notification



@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

# -------------------------
# Import des blueprints
# -------------------------
from routes.auth import auth_bp
from routes.students import student_bp
from routes.modules import module_bp
from routes.notes import note_bp
from routes.notifications import notification_bp
from routes.dashboard import dashboard_bp

# -------------------------
# Enregistrement des blueprints
# -------------------------
app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(module_bp)
app.register_blueprint(note_bp)
app.register_blueprint(notification_bp)
app.register_blueprint(dashboard_bp)

# Initialize Flask-Admin
admin.init_app(app)

# -------------------------
# Création de la base de données si nécessaire
# -------------------------
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return redirect(url_for("dashboard_bp.dashboard"))

# -------------------------
# Lancement de l'application
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
