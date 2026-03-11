from . import cursos
from flask import render_template, request, redirect, url_for, flash
from models import db, Cursos, Maestros
import forms


def _maestro_choices():
    maestros_list = Maestros.query.all()
    return [(m.id, f"{m.nombre} {m.apellidos}") for m in maestros_list]


@cursos.route("/cursos")
def listado():
    cursos_list = Cursos.query.all()
    return render_template("cursos/listado_cursos.html", cursos=cursos_list)


@cursos.route("/cursos/nuevo", methods=["GET", "POST"])
def crear():
    form = forms.CursoForm(request.form)
    form.maestro_id.choices = _maestro_choices()

    if request.method == "POST":
        curso = Cursos(
            nombre=form.nombre.data,
            descripcion=form.descripcion.data,
            maestro_id=form.maestro_id.data,
        )
        db.session.add(curso)
        db.session.commit()
        return redirect(url_for('cursos.listado'))

    return render_template("cursos/crear.html", form=form)


@cursos.route("/cursos/modificar", methods=["GET", "POST"])
def modificar():
    form = forms.CursoForm(request.form)
    form.maestro_id.choices = _maestro_choices()
    id = request.args.get('id')

    if request.method == "GET":
        curso = Cursos.query.get(id)
        if curso:
            form.id.data = curso.id
            form.nombre.data = curso.nombre
            form.descripcion.data = curso.descripcion
            form.maestro_id.data = curso.maestro_id

    if request.method == "POST":
        curso = Cursos.query.get(form.id.data)
        if curso:
            curso.nombre = form.nombre.data
            curso.descripcion = form.descripcion.data
            curso.maestro_id = form.maestro_id.data
            db.session.commit()
        return redirect(url_for('cursos.listado'))

    return render_template("cursos/modificar.html", form=form)


@cursos.route("/cursos/eliminar", methods=["GET", "POST"])
def eliminar():
    form = forms.CursoForm(request.form)
    form.maestro_id.choices = _maestro_choices()
    id = request.args.get('id')

    if request.method == "GET":
        curso = Cursos.query.get(id)
        if curso:
            form.id.data = curso.id
            form.nombre.data = curso.nombre
            form.descripcion.data = curso.descripcion
            form.maestro_id.data = curso.maestro_id

    if request.method == "POST":
        curso = Cursos.query.get(form.id.data)
        if curso:
            db.session.delete(curso)
            db.session.commit()
        return redirect(url_for('cursos.listado'))

    return render_template("cursos/eliminar.html", form=form)


@cursos.route("/cursos/detalles", methods=["GET"])
def detalles():
    curso = None
    id = request.args.get('id')
    if id:
        curso = Cursos.query.get(id)
    if not curso:
        flash("Curso no encontrado", "warning")

    return render_template("cursos/detalles.html", curso=curso)
