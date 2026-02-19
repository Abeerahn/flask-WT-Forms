from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, SubmitField,RadioField,SelectField
from wtforms import validators

class ContactForm(FlaskForm): 
    #change textfeild to stringfeild and required to datarequired
    name = StringField("Candidate Name", [validators.DataRequired("Please Enter Your name")])
    Gender =  RadioField('Gender', choices=[('M','Male'), ('F', 'Female')])
    Address = TextAreaField("Address")
    Age = IntegerField("Age")
    language = SelectField('Programming Language', choices=[('java', 'Java' ), ('py','Python')])
    submit = SubmitField("Submit")
