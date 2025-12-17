import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from extensions import db

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    message = db.Column(db.String(200), nullable=False)
    seen = db.Column(db.Boolean, default=False)

    user = db.relationship("User", backref="notifications")

    def mark_as_seen(self):
        """Marque la notification comme lue"""
        self.seen = True
        db.session.commit()
