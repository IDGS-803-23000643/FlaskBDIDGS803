from . import inscripciones
from flask import render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models import db, Alumnos, Cursos, Inscripcion
import forms


def _alumno_choices():
    alumnos_list = Alumnos.query.all()
    return [(a.id, f"{a.nombre} {a.apellidos}") for a in alumnos_list]


def _curso_choices():
    cursos_list = Cursos.query.all()
    return [(c.id, c.nombre) for c in cursos_list]


@inscripciones.route("/inscripciones", methods=["GET", "POST"])
def listado():
    form = forms.InscripcionForm(request.form)
    form.alumno_id.choices = _alumno_choices()
    form.curso_id.choices = _curso_choices()

    if request.method == "POST":
        inscripcion = Inscripcion(
            alumno_id=form.alumno_id.data,
            curso_id=form.curso_id.data,
        )
        db.session.add(inscripcion)
        try:
            db.session.commit()
            flash("InscripciÃ³n creada", "success")
        except IntegrityError:
            db.session.rollback()
            flash("La inscripciÃ³n ya existe", "warning")
        return redirect(url_for('inscripciones.listado'))

    inscripciones_list = Inscripcion.query.all()

    curso_id = request.args.get('curso_id', type=int)
    alumno_id = request.args.get('alumno_id', type=int)
    alumnos_en_curso = []
    cursos_de_alumno = []
    selected_curso = None
    selected_alumno = None

    if curso_id:
        selected_curso = Cursos.query.get(curso_id)
        if selected_curso:
            alumnos_en_curso = selected_curso.alumnos

    if alumno_id:
        selected_alumno = Alumnos.query.get(alumno_id)
        if selected_alumno:
            cursos_de_alumno = selected_alumno.cursos

    return render_template(
        "inscripciones/listado.html",
        form=form,
        inscripciones=inscripciones_list,
        alumnos_en_curso=alumnos_en_curso,
        cursos_de_alumno=cursos_de_alumno,
        alumnos=Alumnos.query.all(),
        cursos=Cursos.query.all(),
        selected_curso=selected_curso,
        selected_alumno=selected_alumno,
    )


@inscripciones.route("/inscripciones/eliminar", methods=["GET"])
def eliminar():
    id = request.args.get('id')
    ins = Inscripcion.query.get(id)
    if ins:
        db.session.delete(ins)
        db.session.commit()
        flash("InscripciÃ³n eliminada", "success")
    return redirect(url_for('inscripciones.listado'))
