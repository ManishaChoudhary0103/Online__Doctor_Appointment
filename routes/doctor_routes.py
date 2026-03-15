from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db
from models.doctor_model import Doctor
from models.appointment_model import Appointment
from models.user_model import User

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/doctors')
def list_doctors():
    doctors = Doctor.query.all()
    return render_template('doctors.html', doctors=doctors)

# Admin only feature
@doctor_bp.route('/admin', methods=['GET', 'POST'])
@login_required
def admin_panel():
    if current_user.role != 'admin':
        flash('Access denied. Admins only.', 'danger')
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        # Add a new doctor
        name = request.form.get('name')
        specialization = request.form.get('specialization')
        availability = request.form.get('availability')
        
        if name and specialization and availability:
            new_doc = Doctor(name=name, specialization=specialization, availability=availability)
            db.session.add(new_doc)
            db.session.commit()
            flash('Doctor added successfully!', 'success')
            return redirect(url_for('doctor.admin_panel'))
            
    doctors = Doctor.query.all()
    appointments = Appointment.query.all()
    patients = User.query.filter_by(role='patient').all()
    
    return render_template('admin.html', doctors=doctors, appointments=appointments, patients=patients)

@doctor_bp.route('/admin/doctor/edit/<int:doctor_id>', methods=['POST'])
@login_required
def edit_doctor(doctor_id):
    if current_user.role != 'admin':
        return redirect(url_for('index'))
        
    doctor = Doctor.query.get_or_404(doctor_id)
    doctor.name = request.form.get('name')
    doctor.specialization = request.form.get('specialization')
    doctor.availability = request.form.get('availability')
    db.session.commit()
    flash('Doctor updated successfully!', 'success')
    return redirect(url_for('doctor.admin_panel'))

@doctor_bp.route('/admin/doctor/delete/<int:doctor_id>', methods=['POST'])
@login_required
def delete_doctor(doctor_id):
    if current_user.role != 'admin':
        return redirect(url_for('index'))
        
    doctor = Doctor.query.get_or_404(doctor_id)
    # delete associated appointments first
    Appointment.query.filter_by(doctor_id=doctor_id).delete()
    db.session.delete(doctor)
    db.session.commit()
    flash('Doctor removed!', 'success')
    return redirect(url_for('doctor.admin_panel'))
