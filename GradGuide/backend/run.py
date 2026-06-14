import importlib
import importlib.util
import os
import sys
from flask import Flask
from config import config
from datetime import datetime

# Ensure database connection helper is available
from app import db

try:
    dotenv = importlib.import_module('dotenv')
    load_dotenv = getattr(dotenv, 'load_dotenv')
except ImportError:
    load_dotenv = lambda *args, **kwargs: None

try:
    flask_cors = importlib.import_module('flask_cors')
    CORS = getattr(flask_cors, 'CORS')
except ImportError:
    CORS = None

try:
    flask_jwt_extended = importlib.import_module('flask_jwt_extended')
    JWTManager = getattr(flask_jwt_extended, 'JWTManager')
except ImportError:
    JWTManager = None

load_dotenv()

# Add current directory to path for local imports
sys.path.insert(0, os.path.dirname(__file__))


def import_blueprint(module_name, blueprint_name, required=True):
    """Load a blueprint from the local routes directory."""
    try:
        module = importlib.import_module(f'routes.{module_name}')
    except ImportError:
        module_path = os.path.join(os.path.dirname(__file__), 'routes', f'{module_name}.py')
        if not os.path.exists(module_path):
            if required:
                raise
            return None
        spec = importlib.util.spec_from_file_location(f'routes.{module_name}', module_path)
        if spec is None or spec.loader is None:
            raise ImportError(f'Cannot import module routes.{module_name}')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return getattr(module, blueprint_name)


def create_app(config_name='development'):
    """Create and configure the Flask application"""

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(config[config_name])

    # Connect to the local MySQL database
    if not db.connect():
        raise RuntimeError('Unable to connect to the MySQL database. Check your credentials and MySQL server.')

    # Initialize extensions
    if CORS is not None:
        CORS(app,
             resources={r"/api/*": {"origins": "*"}},
             supports_credentials=True,
             allow_headers=["Content-Type", "Authorization"])
    if JWTManager is None:
        raise RuntimeError('flask_jwt_extended is required. Install it with pip install flask-jwt-extended.')
    jwt = JWTManager(app)

    # Create upload folder if it doesn't exist
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    # Register blueprints
    auth_bp = import_blueprint('auth', 'auth_bp')
    users_bp = import_blueprint('users', 'users_bp')
    questions_bp = import_blueprint('questions', 'questions_bp')
    admin_bp = import_blueprint('admin', 'admin_bp')
    alumni_bp = import_blueprint('alumni', 'alumni_bp', required=False)
    mentorships_bp = import_blueprint('mentorships', 'mentorships_bp', required=False)

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(questions_bp, url_prefix='/api/questions')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    if alumni_bp is not None:
        app.register_blueprint(alumni_bp, url_prefix='/api/alumni')
    if mentorships_bp is not None:
        app.register_blueprint(mentorships_bp, url_prefix='/api/mentorships')

    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return {'message': 'Not found'}, 404

    @app.errorhandler(500)
    def server_error(error):
        return {'message': 'Internal server error'}, 500

    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}, 200

    return app


if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True, host='0.0.0.0', port=int(os.getenv('API_PORT', 5000)))
