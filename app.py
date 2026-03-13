from flask import Flask, render_template
from models import db
from flask_wtf.csrf import CSRFProtect
from flask_migrate import Migrate
from config import DevelopmentConfig

# Importar blueprints desde __init__.py de cada módulo
from maestros import maestros
from alumnos import alumnos
from cursos import cursos
from inscripciones import inscripciones
from consultas import consultas

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

# Inicializar extensiones
db.init_app(app)
migrate = Migrate(app, db)
csrf = CSRFProtect(app)

# Registrar blueprints después de inicializar
app.register_blueprint(maestros)
app.register_blueprint(alumnos)
app.register_blueprint(cursos)
app.register_blueprint(inscripciones)
app.register_blueprint(consultas)

# Rutas principales
@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")

# Manejo de errores
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    with app.app_context():
        try:
            db.create_all()
        except Exception as e:
            print("Warning: could not create DB tables:", e)
    app.run(debug=True)