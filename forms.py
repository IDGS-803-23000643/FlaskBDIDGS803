from wtforms import EmailField, Form, StringField, SubmitField
from wtforms.validators import DataRequired, Email


class UserForm(Form):
    name = StringField('Name', validators=[DataRequired(message="El nombre es requerido")])
    apellido = StringField('Apellido', validators=[DataRequired(message="El apellido es requerido")])
    email = EmailField('Email', validators=[DataRequired(message="El email es requerido"), Email(message="El email no es válido")])
