import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Alumnos(db.Model):
    __tablename__ = 'alumnos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apellidos = db.Column(db.String(50))
    email = db.Column(db.String(120))
    telefono = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)
    inscripciones = db.relationship('Inscripcion', back_populates='alumno', cascade='all, delete-orphan')
    cursos = db.relationship('Cursos', secondary='inscripciones', back_populates='alumnos', viewonly=True)


class Maestros(db.Model):
    __tablename__ = 'maestros'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50))
    apellidos = db.Column(db.String(50))
    especialidad = db.Column(db.String(50))
    email = db.Column(db.String(120))
    cursos = db.relationship('Cursos', back_populates='maestro', cascade='all, delete-orphan')


class Cursos(db.Model):
    __tablename__ = 'cursos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    descripcion = db.Column(db.String(200))
    maestro_id = db.Column(db.Integer, db.ForeignKey('maestros.id'), nullable=False)
    maestro = db.relationship('Maestros', back_populates='cursos')
    inscripciones = db.relationship('Inscripcion', back_populates='curso', cascade='all, delete-orphan')
    alumnos = db.relationship('Alumnos', secondary='inscripciones', back_populates='cursos', viewonly=True)


class Inscripcion(db.Model):
    __tablename__ = 'inscripciones'
    id = db.Column(db.Integer, primary_key=True)
    alumno_id = db.Column(db.Integer, db.ForeignKey('alumnos.id'), nullable=False)
    curso_id = db.Column(db.Integer, db.ForeignKey('cursos.id'), nullable=False)
    alumno = db.relationship('Alumnos', back_populates='inscripciones')
    curso = db.relationship('Cursos', back_populates='inscripciones')
    __table_args__ = (
        db.UniqueConstraint('alumno_id', 'curso_id', name='uq_inscripcion_alumno_curso'),
    )
