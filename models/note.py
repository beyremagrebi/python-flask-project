import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from extensions import db

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'))
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'))
    score = db.Column(db.Float)

    student = db.relationship('Student', backref='notes')
    module = db.relationship('Module', backref='notes')
