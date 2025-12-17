from flask_admin import AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from extensions import admin
from models.user import User
from models.student import Student
from models.module import Module
from models.note import Note
from models.notification import Notification

class MyAdminIndexView(AdminIndexView):
    @expose('/')
    def index(self):
        if not current_user.is_authenticated or current_user.role != 'admin':
            return self.render('admin/access_denied.html')
        return super(MyAdminIndexView, self).index()

class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.role == 'admin'

    def inaccessible_callback(self, name, **kwargs):
        return self.render('admin/access_denied.html')

admin.add_view(SecureModelView(User, db.session, name='Users'))
admin.add_view(SecureModelView(Student, db.session, name='Students'))
admin.add_view(SecureModelView(Module, db.session, name='Modules'))
admin.add_view(SecureModelView(Note, db.session, name='Notes'))
admin.add_view(SecureModelView(Notification, db.session, name='Notifications'))
admin.add_view(MyAdminIndexView(name='Dashboard'))
