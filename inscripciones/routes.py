from . import inscripciones
from flask import render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models import db, Alumnos, Cursos, Inscripcion
import forms


def _alumno_choices():
    """Obtiene lista de alumnos para el select del formulario"""
    alumnos_list = Alumnos.query.all()
    return [(a.id, f"{a.nombre} {a.apellidos}") for a in alumnos_list]  # ✅ Corregido


def _curso_choices():
    """Obtiene lista de cursos para el select del formulario"""
    cursos_list = Cursos.query.all()
    return [(c.id, c.nombre) for c in cursos_list]


@inscripciones.route("/")
def listado_inscripciones():
    cursos = Cursos.query.all()
    inscripciones = Inscripcion.query.all()
    
    return render_template(
        "inscripciones/listado.html",
        cursos=cursos,
        inscripciones=inscripciones
    )


@inscripciones.route("/ver_curso/<int:curso_id>")
def ver_curso(curso_id):
    curso = Cursos.query.get_or_404(curso_id)
    alumnos = curso.alumnos
    
    return render_template(
        "inscripciones/ver_curso.html",
        curso=curso,
        alumnos=alumnos
    )


@inscripciones.route("/crear", methods=["GET", "POST"])
def crear():
    form = forms.InscripcionForm(request.form)
    form.alumno_id.choices = _alumno_choices()
    form.curso_id.choices = _curso_choices()

    if request.method == "POST" and form.validate():
        inscripcion = Inscripcion(
            alumno_id=form.alumno_id.data,
            curso_id=form.curso_id.data,
        )
        db.session.add(inscripcion)
        try:
            db.session.commit()
            flash("Inscripción creada", "success")
        except IntegrityError:
            db.session.rollback()
            flash("La inscripción ya existe", "warning")
        return redirect(url_for('inscripciones.listado_inscripciones'))

    return render_template("inscripciones/crear.html", form=form)


@inscripciones.route("/agregar_alumno/<int:curso_id>", methods=["GET", "POST"])
def agregar_alumno(curso_id):
    form = forms.InscripcionForm(request.form)  # ✅ Cambiado de UserForm a InscripcionForm
    form.alumno_id.choices = _alumno_choices()
    form.curso_id.choices = _curso_choices()

    curso = Cursos.query.get_or_404(curso_id)

    if request.method == "POST" and form.validate():
        inscripcion = Inscripcion(
            alumno_id=form.alumno_id.data,
            curso_id=curso_id,
        )
        db.session.add(inscripcion)
        try:
            db.session.commit()
            flash("Alumno inscrito al curso", "success")
        except IntegrityError:
            db.session.rollback()
            flash("El alumno ya está inscrito en este curso", "warning")
        return redirect(url_for('inscripciones.ver_curso', curso_id=curso_id))

    form.curso_id.data = curso_id

    return render_template(
        "inscripciones/agregar_alumno.html",
        form=form,
        curso=curso
    )


@inscripciones.route("/eliminar")
def eliminar():
    curso_id = request.args.get('curso_id', type=int)
    alumno_id = request.args.get('alumno_id', type=int)

    if curso_id and alumno_id:
        inscripcion = Inscripcion.query.filter_by(
            curso_id=curso_id,
            alumno_id=alumno_id
        ).first()
        if inscripcion:
            db.session.delete(inscripcion)
            db.session.commit()
            flash("Alumno eliminado del curso", "success")

    if curso_id:
        return redirect(url_for('inscripciones.ver_curso', curso_id=curso_id))
    return redirect(url_for('inscripciones.listado_inscripciones'))