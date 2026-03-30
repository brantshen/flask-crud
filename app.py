from flask import Flask, render_template, request, url_for, flash, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, IntegerField, EmailField
from wtforms.validators import Length, InputRequired

#  Initialize the project

var =Flask(__name__)

# Database setup
var.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///doom.db'
var.config['SECRET_KEY'] = 'ivbwe9iuwe984949ivcweibi99wef'

# instance of database
db=SQLAlchemy(var)

# Table

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), nullable=False)
    email = db.Column(db.String(60), nullable=False, unique=True)
    course = db.Column(db.String(40), nullable=False)

# Form for student

class StudentForm(FlaskForm):
    name = StringField('Student Name', validators=[InputRequired(), Length(min=5, max=40)], render_kw={'placeholder':'Enter name'})
    email = EmailField('Email', validators=[InputRequired()], render_kw={'placeholder':'Enter name'})
    course = StringField('Course', validators=[InputRequired(), Length(min=4, max=30)], render_kw={'placeholder':'Enter name'})


# Views /pages/routes

# Index Page
@var.route('/')
def index():
    return render_template('index.html')


# Register Page
@var.route('/register', methods=['GET', 'POST'])
def register():
    form = StudentForm()

    if form.validate_on_submit():
        record = Student(name=form.name.data, email=form.email.data, course=form.course.data)
        db.session.add(record)
        db.session.commit()
        return redirect(url_for('view'))

    return render_template('register.html', form=form)


# Edit Page
@var.route('/edit')
def edit():
    return render_template('edit.html')


# View Student Registred
@var.route('/view')
def view():

    studentlog = Student.query.all()

    return render_template('view.html', studentlog=studentlog)



with var.app_context():
    db.create_all()


if __name__ == '__main__':
    var.run(debug=True, port='5050')