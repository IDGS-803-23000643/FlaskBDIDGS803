from flask import Blueprint

cursos = Blueprint('cursos', __name__)

from . import routes  # noqa: E402,F401
