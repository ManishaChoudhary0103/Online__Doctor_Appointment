from datetime import datetime
from . import db

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.String(20), nullable=False) # Store as YYYY-MM-DD
    appointment_time = db.Column(db.String(20), nullable=False) # Store as HH:MM
    status = db.Column(db.String(20), default='Scheduled') # Scheduled, Cancelled, Completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
