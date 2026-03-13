from flask import Blueprint, render_template, request
from models import db, Alumnos, Cursos, Inscripcion

consultas = Blueprint('consultas', __name__)

@consultas.route("/consultas")
def menu():
    return render_template("consultas/menu.html")

@consultas.route("/consultas/alumnos_por_curso", methods=["GET", "POST"])
def alumnos_por_curso():
    """Consulta alumnos inscritos en un curso específico"""
    cursos = Cursos.query.all()
    alumnos = []
    curso_seleccionado = None
    
    if request.method == "POST":
        curso_id = request.form.get('curso_id')
        if curso_id:
            curso_seleccionado = Cursos.query.get(curso_id)
            if curso_seleccionado:
                alumnos = curso_seleccionado.alumnos
    
    return render_template("consultas/alumnos_por_curso.html", 
                         cursos=cursos, 
                         alumnos=alumnos, 
                         curso_seleccionado=curso_seleccionado)

@consultas.route("/consultas/cursos_por_alumno", methods=["GET", "POST"])
def cursos_por_alumno():
    """Consulta cursos en los que está inscrito un alumno"""
    alumnos = Alumnos.query.all()
    cursos = []
    alumno_seleccionado = None
    
    if request.method == "POST":
        alumno_id = request.form.get('alumno_id')
        if alumno_id:
            alumno_seleccionado = Alumnos.query.get(alumno_id)
            if alumno_seleccionado:
                cursos = alumno_seleccionado.cursos
    
    return render_template("consultas/cursos_por_alumno.html", 
                         alumnos=alumnos, 
                         cursos=cursos, 
                         alumno_seleccionado=alumno_seleccionado)