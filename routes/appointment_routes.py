from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.appointment_model import Appointment
from models.doctor_model import Doctor

appointment_bp = Blueprint('appointment', __name__)

@appointment_bp.route('/book/<int:doctor_id>', methods=['GET'])
@login_required
def book_appointment_form(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    return render_template('appointment.html', doctor=doctor)

@appointment_bp.route('/book', methods=['POST'])
@login_required
def book_appointment():
    doctor_id = request.form.get('doctor_id')
    date = request.form.get('date')
    time = request.form.get('time')
    
    if not doctor_id or not date or not time:
        flash('Please provide all details for the appointment.', 'warning')
        return redirect(request.referrer or url_for('doctor.list_doctors'))
        
    # Check if slot already exists
    existing = Appointment.query.filter_by(doctor_id=doctor_id, appointment_date=date, appointment_time=time, status='Scheduled').first()
    if existing:
        flash('This time slot is already booked for this doctor. Please choose a different time.', 'danger')
        return redirect(url_for('appointment.book_appointment_form', doctor_id=doctor_id))
        
    new_app = Appointment(
        patient_id=current_user.id,
        doctor_id=doctor_id,
        appointment_date=date,
        appointment_time=time
    )
    db.session.add(new_app)
    db.session.commit()
    
    flash('Appointment booked successfully!', 'success')
    return redirect(url_for('appointment.dashboard'))

@appointment_bp.route('/dashboard')
@login_required
def dashboard():
    upcoming_appointments = Appointment.query.filter_by(patient_id=current_user.id, status='Scheduled').order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    past_appointments = Appointment.query.filter(Appointment.patient_id == current_user.id, Appointment.status != 'Scheduled').order_by(Appointment.appointment_date.desc()).all()
    
    return render_template('dashboard.html', upcoming=upcoming_appointments, past=past_appointments)

@appointment_bp.route('/appointment/cancel/<int:app_id>', methods=['POST'])
@login_required
def cancel_appointment(app_id):
    appointment = Appointment.query.get_or_404(app_id)
    
    # allow patient to cancel their own appointment or admin to cancel any
    if appointment.patient_id == current_user.id or current_user.role == 'admin':
        appointment.status = 'Cancelled'
        db.session.commit()
        flash('Appointment cancelled.', 'success')
    else:
        flash('Unauthorized action.', 'danger')
        
    if current_user.role == 'admin':
        return redirect(url_for('doctor.admin_panel'))
    return redirect(url_for('appointment.dashboard'))
    
@appointment_bp.route('/admin/appointment/complete/<int:app_id>', methods=['POST'])
@login_required
def complete_appointment(app_id):
    if current_user.role != 'admin':
        return redirect(url_for('index'))
        
    appointment = Appointment.query.get_or_404(app_id)
    appointment.status = 'Completed'
    db.session.commit()
    flash('Appointment marked as completed.', 'success')
    return redirect(url_for('doctor.admin_panel'))
