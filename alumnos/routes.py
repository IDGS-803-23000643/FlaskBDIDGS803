from . import alumnos
from flask import render_template, request, redirect, url_for
from models import db, Alumnos
import forms


@alumnos.route("/alumnos")
def listado():
    form = forms.UserForm(request.form)
    alumnos_list = Alumnos.query.all()
    return render_template("alumnos/alumnos_listado.html", form=form, alumnos=alumnos_list)


@alumnos.route("/alumnos/nuevo", methods=['GET', 'POST'])
def crear():
    form = forms.UserForm(request.form)
    if request.method == 'POST':
        alumno = Alumnos(
            nombre=form.nombre.data,
            apellidos=form.apellidos.data,
            telefono=form.telefono.data,
            email=form.email.data,
        )
        db.session.add(alumno)
        db.session.commit()
        return redirect(url_for('alumnos.listado'))
    return render_template("alumnos/alumnos_crear.html", form=form)


@alumnos.route("/alumnos/modificar", methods=["GET", "POST"])
def modificar():
    form = forms.UserForm(request.form)
    id = request.args.get('id')

    if request.method == "GET":
        alumno = Alumnos.query.get(id)
        if alumno:
            form.id.data = alumno.id
            form.nombre.data = alumno.nombre
            form.apellidos.data = alumno.apellidos
            form.telefono.data = alumno.telefono
            form.email.data = alumno.email

    if request.method == "POST":
        alumno = Alumnos.query.get(form.id.data)
        if alumno:
            alumno.nombre = form.nombre.data
            alumno.apellidos = form.apellidos.data
            alumno.telefono = form.telefono.data
            alumno.email = form.email.data
            db.session.commit()
        return redirect(url_for('alumnos.listado'))

    return render_template("alumnos/alumnos_modificar.html", form=form)


@alumnos.route("/alumnos/eliminar", methods=["GET", "POST"])
def eliminar():
    form = forms.UserForm(request.form)
    id = request.args.get('id')

    if request.method == "GET":
        alumno = Alumnos.query.get(id)
        if alumno:
            form.id.data = alumno.id
            form.nombre.data = alumno.nombre
            form.apellidos.data = alumno.apellidos
            form.telefono.data = alumno.telefono
            form.email.data = alumno.email

    if request.method == "POST":
        alumno = Alumnos.query.get(form.id.data)
        if alumno:
            db.session.delete(alumno)
            db.session.commit()
        return redirect(url_for('alumnos.listado'))

    return render_template("alumnos/alumnos_eliminar.html", form=form)


@alumnos.route("/alumnos/detalles", methods=["GET","POST"])
def detalles():
    nombre = ""
    apellidos = ""
    email = ""
    telefono = ""

    if request.method == "GET":
        id = request.args.get('id')
        alumno = db.session.query(Alumnos).filter(Alumnos.id == id).first()

        if alumno:
            nombre = alumno.nombre
            apellidos = alumno.apellidos
            email = alumno.email
            telefono = alumno.telefono

        return render_template("alumnos/alumnos_detalles.html", nombre=nombre, apellidos=apellidos, email=email, telefono=telefono)

    return render_template("alumnos/alumnos_detalles.html")