# Ce fichier permet à Python de traiter le dossier models comme un package

# Importer les modèles pour faciliter l'accès depuis app.py ou d'autres fichiers
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from extensions import db
from .user import User

# Define the association table for many-to-many relationship between Student and Module
student_module = db.Table('student_module',
    db.Column('student_id', db.Integer, db.ForeignKey('student.id'), primary_key=True),
    db.Column('module_id', db.Integer, db.ForeignKey('module.id'), primary_key=True)
)

from .student import Student
from .module import Module
from .note import Note
from .notification import Notification
