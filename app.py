

from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Alumnos
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
import forms

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)
csrf = CSRFProtect(app)


@app.route("/")
@app.route("/index")
def index():
	create_form = forms.UserForm(request.form)
	alum = Alumnos.query.all()
	return render_template("index.html", form=create_form, alumnos=alum)


@app.route("/Alumnos",methods=['POST','GET'])
def alumnos():
	create_form = forms.UserForm(request.form)
	if request.method == 'POST':
		alumno = Alumnos(
			nombre=create_form.nombre.data,
			aPaterno=create_form.aPaterno.data,
			aMaterno=create_form.aMaterno.data,
			email=create_form.email.data,
		)
		db.session.add(alumno)
		db.session.commit()
		return redirect(url_for('index'))
	return render_template("alumnos.html", form=create_form)

@app.route("/detalles",methods=["GET","POST"])
def detalles():
	nombre = ""
	aPaterno = ""
	email = ""
	if request.method == "GET":
		id = request.args.get('id')
		alum1 = db.session.query(Alumnos).filter(Alumnos.id == id).first()
		if alum1:
			nombre = alum1.nombre
			aPaterno = alum1.aPaterno
			email = alum1.email

		return render_template("detalles.html",nombre = nombre, aPaterno = aPaterno, email = email)
	return render_template("detalles.html")
@app.errorhandler(404)
def page_not_found(e):
    
	return render_template("404.html"), 404


if __name__ == '__main__':
	db.init_app(app)
	with app.app_context():
		try:
			db.create_all()
		except Exception as e:
			print('Warning: could not create DB tables:', e)
	app.run(debug=True)