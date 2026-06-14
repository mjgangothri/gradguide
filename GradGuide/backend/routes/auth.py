from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity  # type: ignore[import]
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User
from app import db
import re

auth_bp = Blueprint('auth', __name__)

# Helper function to validate email
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    # Validate required fields
    required_fields = ['email', 'full_name', 'password', 'role']
    for field in required_fields:
        if not data.get(field):
            return jsonify({'success': False, 'message': f'Missing {field}'}), 400
    
    email = data.get('email').lower()
    full_name = data.get('full_name')
    password = data.get('password')
    role = data.get('role').lower()
    
    # Validate email format
    if not is_valid_email(email):
        return jsonify({'success': False, 'message': 'Invalid email format'}), 400
    
    # Validate password strength
    if len(password) < 6:
        return jsonify({'success': False, 'message': 'Password must be at least 6 characters'}), 400
    
    # Check if user already exists
    if User.get_user_by_email(email):
        return jsonify({'success': False, 'message': 'Email already registered'}), 409
    
    # Validate role
    if role not in ['student', 'alumni']:
        return jsonify({'success': False, 'message': 'Invalid role'}), 400
    
    # Hash password
    password_hash = generate_password_hash(password)
    
    # Additional fields based on role
    additional_data = {}
    if role == 'student':
        additional_data['branch'] = data.get('branch')
        additional_data['year'] = data.get('year')
    elif role == 'alumni':
        additional_data['graduation_year'] = data.get('graduation_year')
        additional_data['company'] = data.get('company')
        additional_data['position'] = data.get('position')
    
    # Create user
    user_id = User.create_user(email, full_name, password_hash, role, **additional_data)
    
    if user_id:
        return jsonify({
            'success': True,
            'message': 'Registration successful. Please wait for admin approval if you\'re an alumni.',
            'user_id': user_id
        }), 201
    else:
        return jsonify({'success': False, 'message': 'Registration failed'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    data = request.get_json()
    
    if not data.get('email') or not data.get('password'):
        return jsonify({'success': False, 'message': 'Missing email or password'}), 400
    
    email = data.get('email').lower()
    password = data.get('password')
    
    # Get user
    user = User.get_user_by_email(email)
    
    if not user:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    # Check password
    if not check_password_hash(user['password_hash'], password):
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    # Check if alumni is verified (except for admin)
    if user['role'] == 'alumni' and not user['verified']:
        return jsonify({'success': False, 'message': 'Your account is pending admin approval'}), 403
    
    # Create JWT token
    access_token = create_access_token(identity=str(user['id']))
    
    # Remove sensitive data
    user_data = {
        'id': user['id'],
        'email': user['email'],
        'full_name': user['full_name'],
        'role': user['role'],
        'branch': user.get('branch'),
        'year': user.get('year'),
        'company': user.get('company'),
        'position': user.get('position')
    }
    
    return jsonify({
        'success': True,
        'message': 'Login successful',
        'token': access_token,
        'user': user_data
    }), 200

@auth_bp.route('/verify-token', methods=['POST'])
@jwt_required()
def verify_token():
    """Verify JWT token"""
    user_id = get_jwt_identity()
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    user_data = {
        'id': user['id'],
        'email': user['email'],
        'full_name': user['full_name'],
        'role': user['role']
    }
    
    return jsonify({'success': True, 'user': user_data}), 200
