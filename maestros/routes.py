from . import maestros
from models import db
from models import Maestros
from flask import render_template, request, redirect, url_for, flash
import forms


@maestros.route("/maestros")
def listado_maestros():
    create_form = forms.MaestroForm(request.form)
    maestro = Maestros.query.all()
    return render_template("maestros/maestros_listado.html", form=create_form, maestros=maestro)

@maestros.route('/crearMaestro', methods=['GET', 'POST'])
def crear():
    create_form = forms.MaestroForm(request.form)
    
    if request.method == 'POST' and create_form.validate():
        maestro = Maestros(
            nombre=create_form.nombre.data,
            apellidos=create_form.apellidos.data,
            especialidad=create_form.especialidad.data,
            email=create_form.email.data,
        )
        db.session.add(maestro)
        db.session.commit()
        flash("Maestro creado exitosamente", "success")
        return redirect(url_for('maestros.listado_maestros'))

    return render_template("maestros/maestros_crear.html", form=create_form)


@maestros.route('/modificarMaestros', methods=["GET", "POST"])
def modificar():
    form = forms.MaestroForm(request.form)
    id = request.args.get('id')
    m = Maestros.query.get(id)

    if request.method == "GET" and m:
        form.id.data = id
        form.nombre.data = m.nombre
        form.apellidos.data = m.apellidos
        form.especialidad.data = m.especialidad
        form.email.data = m.email

    if request.method == "POST" and form.validate():
        if m:
            m.nombre = form.nombre.data
            m.apellidos = form.apellidos.data
            m.especialidad = form.especialidad.data
            m.email = form.email.data
            db.session.commit()
            flash("Maestro actualizado exitosamente", "success")
        return redirect(url_for('maestros.listado_maestros'))

    return render_template("maestros/maestros_modificar.html", form=form)


@maestros.route('/eliminarMaestros', methods=["GET", "POST"])
def eliminar():
    form = forms.MaestroForm(request.form)
    id = request.args.get('id')
    m = Maestros.query.get(id)

    if request.method == "GET" and m:
        form.id.data = id
        form.nombre.data = m.nombre
        form.apellidos.data = m.apellidos
        form.especialidad.data = m.especialidad
        form.email.data = m.email

    if request.method == "POST" and form.validate():
        if m:
            db.session.delete(m)
            db.session.commit()
            flash("Maestro eliminado exitosamente", "success")
        return redirect(url_for('maestros.listado_maestros'))

    return render_template("maestros/maestros_eliminar.html", form=form)


@maestros.route("/detallesMaestro", methods=["GET"])
def detalles():
    id = request.args.get('id')
    maestro = Maestros.query.get(id)

    if maestro:
        return render_template(
            "maestros/maestros_detalles.html",
            nombre=maestro.nombre,
            apellidos=maestro.apellidos,
            email=maestro.email,
            especialidad=maestro.especialidad
        )
    
    flash("Maestro no encontrado", "error")
    return redirect(url_for('maestros.listado_maestros'))
