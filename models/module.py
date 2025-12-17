import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from extensions import db
from . import student_module

class Module(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    code = db.Column(db.String(20))
    teacher = db.Column(db.String(50))
    students = db.relationship("Student", secondary=student_module, back_populates="modules")
