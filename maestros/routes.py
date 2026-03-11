from . import maestros
from models import db
from models import Maestros
from flask import render_template, request, redirect, url_for, flash, g
import forms
from flask_wtf import FlaskForm

@maestros.route("/maestros")
def listado_maestros():
	create_form = forms.UserForm(request.form)
	maestro = Maestros.query.all()
	return render_template("maestros/listadoMaes.html", form=create_form, maestros=maestro)


@maestros.route('/Maestro',methods=['GET','POST'])
def crear():
    create_form = forms.MaestroForm(request.form)
    if request.method == 'POST':
        maestro = Maestros(
            nombre=create_form.nombre.data,
            apellidos=create_form.apellidos.data,
            especialidad=create_form.especialidad.data,
            email=create_form.email.data,
        )
        db.session.add(maestro)
        db.session.commit()
        return redirect(url_for('maestros.listado_maestros'))

    maestros_list = Maestros.query.all()
    return render_template("maestros/Maestros.html", form=create_form, maestros=maestros_list)


@maestros.route('/modificarMaestros',methods=["GET","POST"])
def modificar():
    form = forms.MaestroForm(request.form)
    id = request.args.get('id')

    if request.method == "GET":
        m = Maestros.query.get(id)
        if m:
            form.id.data = id
            form.nombre.data = m.nombre
            form.apellidos.data = m.apellidos
            form.especialidad.data = m.especialidad
            form.email.data = m.email

    if request.method == "POST":
        id = form.id.data
        m = Maestros.query.get(id)
        if m:
            m.nombre = form.nombre.data
            m.apellidos = form.apellidos.data
            m.especialidad = form.especialidad.data
            m.email = form.email.data
            db.session.commit()

        return redirect(url_for('maestros.listado_maestros'))

    return render_template("maestros/modificar.html", form=form)


@maestros.route('/eliminarMaestros',methods=["GET","POST"])
def eliminar():
    form = forms.MaestroForm(request.form)
    id = request.args.get('id')

    if request.method == "GET":
        m = Maestros.query.get(id)
        if m:
            form.id.data = id
            form.nombre.data = m.nombre
            form.apellidos.data = m.apellidos
            form.especialidad.data = m.especialidad
            form.email.data = m.email

    if request.method == "POST":
        id = form.id.data
        m = Maestros.query.get(id)
        if m:
            db.session.delete(m)
            db.session.commit()

        return redirect(url_for('maestros.listado_maestros'))

    return render_template("maestros/eliminar.html", form=form)


@maestros.route("/detallesMaestro", methods=["GET","POST"])
def detallesMaestro():
    nombre = ""
    apellidos = ""
    email = ""
    especialidad = ""

    if request.method == "GET":
        id = request.args.get('id')
        maestro = db.session.query(Maestros).filter(Maestros.id == id).first()

        if maestro:
            nombre = maestro.nombre
            apellidos = maestro.apellidos
            especialidad = maestro.especialidad
            email = maestro.email

    return render_template(
        "maestros/detalles.html",
        nombre=nombre,
        apellidos=apellidos,
        email=email,
        especialidad=especialidad
    )


@maestros.route('/perfil/<nombre>')
def perfil(nombre):
    return f"Perfil de {nombre}"