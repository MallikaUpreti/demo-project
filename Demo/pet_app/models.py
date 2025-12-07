from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Pet(db.Model):
    __tablename__ = 'pets'
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer)
    owner_email = db.Column(db.String(200))
    dog_breed = db.Column(db.String(100))
    age = db.Column(db.Integer)

    medical_records = db.relationship('MedicalRecord', backref='pet', lazy=True)


class MedicalRecord(db.Model):
    __tablename__ = 'medical_records'
    id = db.Column(db.Integer, primary_key=True)
    pet_id = db.Column(db.Integer, db.ForeignKey('pets.id'), nullable=False)

    past_disease = db.Column(db.String(200))
    vaccination = db.Column(db.String(200))
    last_checkup_date = db.Column(db.Date)

    prescriptions = db.relationship('Prescription', backref='record', lazy=True)


class Prescription(db.Model):
    __tablename__ = 'prescriptions'
    id = db.Column(db.Integer, primary_key=True)
    record_id = db.Column(db.Integer, db.ForeignKey('medical_records.id'), nullable=False)

    medicine_name = db.Column(db.String(200))
    reason = db.Column(db.String(300))
    duration = db.Column(db.String(100))
