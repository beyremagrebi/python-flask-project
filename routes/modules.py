from flask import Blueprint, render_template, request, redirect, url_for
from extensions import db
from models.module import Module

module_bp = Blueprint('module_bp', __name__, url_prefix='/modules')

@module_bp.route("/")
def list_modules():
    modules = Module.query.all()
    return render_template("modules.html", modules=modules)

@module_bp.route("/add", methods=["GET", "POST"])
def add_module():
    if request.method == "POST":
        name = request.form.get("name")
        code = request.form.get("code")
        teacher = request.form.get("teacher")
        new_module = Module(name=name , code=code,teacher=teacher)
        db.session.add(new_module)
        db.session.commit()
        return redirect(url_for("module_bp.list_modules"))
    return render_template("add_module.html")
