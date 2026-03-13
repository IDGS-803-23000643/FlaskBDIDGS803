
from flask import Blueprint

maestros = Blueprint(
    'maestros',
    __name__,
    template_folder='templates',
    static_folder='static',
    url_prefix='/maestros'
)

from . import routes