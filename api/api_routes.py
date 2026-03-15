# Placeholder for api routes
from flask import Blueprint, jsonify, request
from models import db
from models.user_model import User
from models.doctor_model import Doctor
from models.appointment_model import Appointment
from werkzeug.security import generate_password_hash, check_password_hash

api_bp = Blueprint('api', __name__)

@api_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or not 'email' in data or not 'password' in data:
        return jsonify({'error': 'Missing data'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'User already exists'}), 400
    
    new_user = User(
        name=data.get('name', 'User'),
        email=data['email'],
        password_hash=generate_password_hash(data['password']),
        role='patient'
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User created successfully'}), 201

@api_bp.route('/doctors', methods=['GET'])
def get_doctors():
    doctors = Doctor.query.all()
    result = []
    for d in doctors:
        result.append({
            'id': d.id,
            'name': d.name,
            'specialization': d.specialization,
            'availability': d.availability
        })
    return jsonify({'doctors': result})

@api_bp.route('/appointments', methods=['GET'])
def get_appointments():
    appointments = Appointment.query.all()
    result = []
    for a in appointments:
        result.append({
            'id': a.id,
            'patient_id': a.patient_id,
            'doctor_id': a.doctor_id,
            'date': a.appointment_date,
            'time': a.appointment_time,
            'status': a.status
        })
    return jsonify({'appointments': result})
