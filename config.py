import os

class Config:
    SECRET_KEY = "secret-key-flask"
    SQLALCHEMY_DATABASE_URI = "sqlite:///instance/app.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOADED_PHOTOS_DEST = os.path.join(os.getcwd(), 'static/uploads')
    
    LANGUAGES = ['fr', 'en']
