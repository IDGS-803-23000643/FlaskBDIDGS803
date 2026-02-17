from flask import Flask, render_template, request, redirect, url_for, flash
from models import db
from models import db, Alumno
from flask_wtf import FlaskForm
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
from flask import g

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

csrf = CSRFProtect(app)



@app.route("/")
@app.route("/index")
def index():
	return render_template("index.html")

@app.route("/")
@app.route("/alumnos")
def alumnos():
	return render_template("Alumnos.html")

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == '__main__':
	
	csrf.init_app(app)
	with app.app_context():
		db.create_all()
		db.init_app(app)
	app.run(debug=True)
