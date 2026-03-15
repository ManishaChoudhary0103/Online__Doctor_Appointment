import os
from flask import Flask, render_template
from config import Config
from models import db
from models.user_model import User
from models.doctor_model import Doctor
from models.appointment_model import Appointment
from flask_login import LoginManager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Import Blueprints
    from routes.auth_routes import auth_bp
    from routes.doctor_routes import doctor_bp
    from routes.appointment_routes import appointment_bp
    from api.api_routes import api_bp

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(doctor_bp)
    app.register_blueprint(appointment_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    # Main index route
    @app.route('/')
    def index():
        doctors = Doctor.query.limit(4).all()
        return render_template('index.html', doctors=doctors)
        
    @app.context_processor
    def inject_now():
        from datetime import datetime
        return {'now': datetime.utcnow()}

    return app

app = create_app()

if __name__ == '__main__':
    # Ensure database folder exists
    os.makedirs(os.path.join(app.root_path, 'database'), exist_ok=True)
    
    with app.app_context():
        db.create_all()
        
    app.run(debug=True, port=5000)
