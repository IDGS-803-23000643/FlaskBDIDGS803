from wtforms import EmailField, Form, StringField
from wtforms.validators import DataRequired, Email


class UserForm(Form):
    nombre = StringField('Nombre', validators=[DataRequired(message="El nombre es requerido")])
    aPaterno = StringField('Apellido Paterno', validators=[DataRequired(message="El apellido paterno es requerido")])
    aMaterno = StringField('Apellido Materno', validators=[DataRequired(message="El apellido materno es requerido")])
    email = EmailField('Email', validators=[DataRequired(message="El email es requerido"), Email(message="El email no es válido")])
