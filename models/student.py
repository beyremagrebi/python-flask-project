import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from extensions import db
from . import student_module

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    email = db.Column(db.String(100))
    level = db.Column(db.String(30))
    photo = db.Column(db.String(100))
    modules = db.relationship("Module", secondary=student_module, back_populates="students")
