from flask import Blueprint

inscripciones = Blueprint(
    'inscripciones',
    __name__,
    template_folder='templates',
    static_folder='static',
    url_prefix='/inscripciones'
)

from . import routes
