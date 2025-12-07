from flask import Flask, request, jsonify, render_template
from config import Config
from models import db, Pet, MedicalRecord
import os
from models import Prescription

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

# Home page: Add pet
@app.route('/')
def index():
    return render_template('add_pet.html')

# Add pet API
@app.route('/add_pet', methods=['POST'])
def add_pet():
    data = request.get_json()
    new_pet = Pet(
        owner_email=data['owner_email'],
        dog_breed=data['dog_breed'],
        age=data['age']
    )
    db.session.add(new_pet)
    db.session.commit()
    return jsonify({"message": f"Pet {data['dog_breed']} added successfully!"})

# Add medical record / appointment for a pet
@app.route('/add_record/<int:pet_id>', methods=['GET', 'POST'])
def add_record(pet_id):
    pet = Pet.query.get(pet_id)
    if not pet:
        return f"Pet ID {pet_id} not found!", 404

    if request.method == 'GET':
        return render_template('add_record.html', pet=pet)

    data = request.get_json()
    new_record = MedicalRecord(
        pet_id=pet_id,
        past_disease=data.get('past_disease', ''),
        vaccination=data.get('vaccination', ''),
        last_checkup_date=data.get('last_checkup_date')
    )
    db.session.add(new_record)
    db.session.commit()
    return jsonify({"message": f"Medical record added for Pet ID {pet_id}!"})
@app.route('/add_prescription/<int:record_id>', methods=['GET', 'POST'])
def add_prescription(record_id):
    record = MedicalRecord.query.get(record_id)
    if not record:
        return f"Medical Record ID {record_id} not found!", 404

    if request.method == 'GET':
        return render_template('add_prescription.html', record=record)

    # POST request: Add prescription
    data = request.get_json()
    new_prescription = Prescription(
        record_id=record_id,
        medicine_name=data.get('medicine_name', ''),
        reason=data.get('reason', ''),
        duration=data.get('duration', '')
    )
    db.session.add(new_prescription)
    db.session.commit()
    return jsonify({"message": f"Prescription added for Record ID {record_id}!"})

@app.route('/pet_history/<int:pet_id>')
def pet_history(pet_id):
    pet = Pet.query.get(pet_id)
    if not pet:
        return f"Pet ID {pet_id} not found!", 404
    return render_template('pet_history.html', pet=pet)


# Export pets to txt file
@app.route('/export_pets')
def export_pets():
    pets = Pet.query.all()
    file_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'pets.txt')
    with open(file_path, 'w') as f:
        for pet in pets:
            line = f"ID: {pet.id}, Owner: {pet.owner_email}, Breed: {pet.dog_breed}, Age: {pet.age}\n"
            f.write(line)
    return f"All pets exported to {file_path} successfully!"


# Optional: View all pets in browser
@app.route('/pets')
def show_pets():
    pets = Pet.query.all()
    return render_template('pet_list.html', pets=pets)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
