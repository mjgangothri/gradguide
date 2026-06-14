from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity  # type: ignore[reportMissingImports]
from models.user import User

users_bp = Blueprint('users', __name__)

@users_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get user profile"""
    user_id = get_jwt_identity()
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    # Get user statistics
    from app import db
    
    # Count questions
    questions_result = db.fetch_one(
        "SELECT COUNT(*) as count FROM questions WHERE user_id = %s",
        (user_id,)
    )
    questions_count = questions_result['count'] if questions_result else 0
    
    # Count answers
    answers_result = db.fetch_one(
        "SELECT COUNT(*) as count FROM answers WHERE user_id = %s",
        (user_id,)
    )
    answers_count = answers_result['count'] if answers_result else 0
    
    # Count helpful votes
    helpful_result = db.fetch_one(
        "SELECT SUM(helpful_count) as total FROM answers WHERE user_id = %s",
        (user_id,)
    )
    helpful_count = helpful_result['total'] if helpful_result and helpful_result['total'] else 0
    
    # Count mentorships
    if user['role'] == 'alumni':
        mentorship_result = db.fetch_one(
            "SELECT COUNT(*) as count FROM mentorships WHERE mentor_id = %s AND status = 'accepted'",
            (user_id,)
        )
    else:
        mentorship_result = db.fetch_one(
            "SELECT COUNT(*) as count FROM mentorships WHERE student_id = %s AND status = 'accepted'",
            (user_id,)
        )
    mentorship_count = mentorship_result['count'] if mentorship_result else 0
    
    user_data = {
        'id': user['id'],
        'email': user['email'],
        'full_name': user['full_name'],
        'role': user['role'],
        'bio': user.get('bio'),
        'branch': user.get('branch'),
        'year': user.get('year'),
        'interests': user.get('interests'),
        'company': user.get('company'),
        'position': user.get('position'),
        'expertise': user.get('expertise'),
        'availability': user.get('availability'),
        'questionsCount': questions_count,
        'answersCount': answers_count,
        'helpfulCount': helpful_count,
        'mentorshipCount': mentorship_count
    }
    
    return jsonify({'success': True, 'data': user_data}), 200

@users_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """Update user profile"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Update user
    success = User.update_user(user_id, **data)
    
    if success:
        user = User.get_user_by_id(user_id)
        user_data = {
            'id': user['id'],
            'email': user['email'],
            'full_name': user['full_name'],
            'role': user['role'],
            'bio': user.get('bio'),
            'branch': user.get('branch'),
            'year': user.get('year'),
            'company': user.get('company'),
            'position': user.get('position')
        }
        return jsonify({'success': True, 'message': 'Profile updated', 'data': user_data}), 200
    else:
        return jsonify({'success': False, 'message': 'Update failed'}), 500

@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    user_data = {
        'id': user['id'],
        'full_name': user['full_name'],
        'bio': user.get('bio'),
        'role': user['role']
    }
    
    # Add role-specific data
    if user['role'] == 'alumni':
        user_data['company'] = user.get('company')
        user_data['position'] = user.get('position')
        user_data['expertise'] = user.get('expertise')
    elif user['role'] == 'student':
        user_data['branch'] = user.get('branch')
        user_data['year'] = user.get('year')
    
    return jsonify({'success': True, 'data': user_data}), 200
