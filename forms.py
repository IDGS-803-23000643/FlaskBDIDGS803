from wtforms import EmailField, Form, StringField, HiddenField, SelectField, TextAreaField
from wtforms.validators import DataRequired, Email


class UserForm(Form):
    id = HiddenField('ID')
    nombre = StringField('Nombre', validators=[DataRequired(message="El nombre es requerido")])
    apellidos = StringField('Apellidos', validators=[DataRequired(message="Los apellidos son requeridos")])
    telefono = StringField('TelÃ©fono', validators=[DataRequired(message="El telÃ©fono es requerido")])
    email = EmailField('Email', validators=[DataRequired(message="El email es requerido"), Email(message="El email no es vÃ¡lido")])
    # field used by maestros
    especialidad = StringField('Especialidad')


class MaestroForm(Form):
    id = HiddenField('ID')
    nombre = StringField('Nombre', validators=[DataRequired(message="El nombre es requerido")])
    apellidos = StringField('Apellidos', validators=[DataRequired(message="Los apellidos son requeridos")])
    especialidad = StringField('Especialidad', validators=[DataRequired(message="La especialidad es requerida")])
    email = EmailField('Email', validators=[DataRequired(message="El email es requerido"), Email(message="El email no es vÃ¡lido")])


class CursoForm(Form):
    id = HiddenField('ID')
    nombre = StringField('Nombre', validators=[DataRequired(message="El nombre es requerido")])
    descripcion = TextAreaField('DescripciÃ³n')
    maestro_id = SelectField('Maestro', coerce=int, validators=[DataRequired(message="El maestro es requerido")])


class InscripcionForm(Form):
    alumno_id = SelectField('Alumno', coerce=int, validators=[DataRequired(message="El alumno es requerido")])
    curso_id = SelectField('Curso', coerce=int, validators=[DataRequired(message="El curso es requerido")])
