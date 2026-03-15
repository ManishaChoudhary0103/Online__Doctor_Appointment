from . import db

class Doctor(db.Model):
    __tablename__ = 'doctors'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    availability = db.Column(db.String(255), nullable=False) # e.g. "Mon-Fri, 9AM-5PM"
    image_url = db.Column(db.String(255), default='doctor_default.jpg')
    
    appointments = db.relationship('Appointment', backref='doctor', lazy=True)
