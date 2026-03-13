from flask import Blueprint

cursos = Blueprint(
    'cursos',
    __name__,
    template_folder='templates',
    static_folder='static',
    url_prefix='/cursos'
)

from . import routes
