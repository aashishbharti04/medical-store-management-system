"""WTForms definitions — server-side validation + CSRF for every form."""

from __future__ import annotations

from flask_wtf import FlaskForm
from wtforms import (
    DecimalField,
    IntegerField,
    PasswordField,
    StringField,
    SubmitField,
    TextAreaField,
)
from wtforms.validators import (
    DataRequired,
    Length,
    NumberRange,
    Optional,
    Regexp,
)

PHONE = Regexp(r"^[0-9+\-\s]{6,20}$", message="Enter a valid phone number.")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(max=60)])
    password = PasswordField("Password", validators=[DataRequired(), Length(max=128)])
    submit = SubmitField("Sign in")


class PatientForm(FlaskForm):
    name = StringField("Full name", validators=[DataRequired(), Length(max=120)])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=0, max=150)])
    doctor_consulted = StringField("Doctor consulted", validators=[Optional(), Length(max=120)])
    address = TextAreaField("Address", validators=[Optional(), Length(max=255)])
    phone = StringField("Phone", validators=[Optional(), PHONE])
    submit = SubmitField("Save patient")


class EmployeeForm(FlaskForm):
    name = StringField("Full name", validators=[DataRequired(), Length(max=120)])
    profession = StringField("Profession", validators=[Optional(), Length(max=120)])
    salary = DecimalField("Salary", validators=[DataRequired(), NumberRange(min=0)], places=2)
    address = TextAreaField("Address", validators=[Optional(), Length(max=255)])
    phone = StringField("Phone", validators=[Optional(), PHONE])
    submit = SubmitField("Save employee")


class CustomerForm(FlaskForm):
    account_number = StringField("Account number", validators=[DataRequired(), Length(max=30)])
    name = StringField("Full name", validators=[DataRequired(), Length(max=120)])
    age = IntegerField("Age", validators=[Optional(), NumberRange(min=0, max=150)])
    address = TextAreaField("Address", validators=[Optional(), Length(max=255)])
    phone = StringField("Phone", validators=[Optional(), PHONE])
    balance_amount = DecimalField(
        "Balance amount", validators=[Optional(), NumberRange(min=0)], places=2, default=0
    )
    submit = SubmitField("Save customer")


class MedicineForm(FlaskForm):
    name = StringField("Medicine name", validators=[DataRequired(), Length(max=120)])
    code = StringField("Code", validators=[DataRequired(), Length(max=30)])
    gst = DecimalField("GST", validators=[Optional(), NumberRange(min=0)], places=2, default=0)
    sgst = DecimalField("SGST", validators=[Optional(), NumberRange(min=0)], places=2, default=0)
    unit_cost = DecimalField("Unit cost", validators=[DataRequired(), NumberRange(min=0)], places=2)
    stock = IntegerField("Stock", validators=[Optional(), NumberRange(min=0)], default=0)
    submit = SubmitField("Save medicine")


class BillItemForm(FlaskForm):
    """Single-line bill creation (kept simple; multi-line handled in the view)."""

    customer_name = StringField("Customer", validators=[DataRequired(), Length(max=120)])
    medicine_name = StringField("Medicine", validators=[DataRequired(), Length(max=120)])
    quantity = IntegerField("Quantity", validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField("Add to bill")
