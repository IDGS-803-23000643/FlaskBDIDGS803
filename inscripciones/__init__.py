from flask import Blueprint

inscripciones = Blueprint('inscripciones', __name__)

from . import routes  # noqa: E402,F401
