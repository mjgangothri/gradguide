from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity  # type: ignore[import]
from models.user import User
from app import db

admin_bp = Blueprint('admin', __name__)

# Middleware to check admin role
def check_admin(f):
    @jwt_required()
    def decorated(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.get_user_by_id(user_id)
        
        if not user or user['role'] != 'admin':
            return jsonify({'success': False, 'message': 'Admin access required'}), 403
        
        return f(*args, **kwargs)
    
    decorated.__name__ = f.__name__
    return decorated

@admin_bp.route('/stats', methods=['GET'])
@check_admin
def get_stats():
    """Get admin dashboard statistics"""
    
    # Total users
    total_users = db.fetch_one("SELECT COUNT(*) as count FROM users")
    
    # Pending alumni
    pending_alumni = db.fetch_one("SELECT COUNT(*) as count FROM users WHERE role = 'alumni' AND verified = 0")
    
    # Reported content
    reported_content = db.fetch_one("SELECT COUNT(*) as count FROM reports WHERE resolved = 0")
    
    # Total questions
    total_questions = db.fetch_one("SELECT COUNT(*) as count FROM questions")
    
    return jsonify({
        'success': True,
        'data': {
            'totalUsers': total_users['count'] if total_users else 0,
            'pendingAlumni': pending_alumni['count'] if pending_alumni else 0,
            'reportedContent': reported_content['count'] if reported_content else 0,
            'totalQuestions': total_questions['count'] if total_questions else 0
        }
    }), 200

@admin_bp.route('/pending-alumni', methods=['GET'])
@check_admin
def get_pending_alumni():
    """Get pending alumni for approval"""
    alumni = User.get_pending_alumni()
    
    return jsonify({
        'success': True,
        'data': alumni
    }), 200

@admin_bp.route('/approve-alumni/<int:user_id>', methods=['POST'])
@check_admin
def approve_alumni(user_id):
    """Approve alumni"""
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    if user['role'] != 'alumni':
        return jsonify({'success': False, 'message': 'User is not alumni'}), 400
    
    success = User.approve_alumni(user_id)
    
    if success:
        return jsonify({'success': True, 'message': 'Alumni approved'}), 200
    else:
        return jsonify({'success': False, 'message': 'Operation failed'}), 500

@admin_bp.route('/reject-alumni/<int:user_id>', methods=['POST'])
@check_admin
def reject_alumni(user_id):
    """Reject alumni"""
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    if user['role'] != 'alumni':
        return jsonify({'success': False, 'message': 'User is not alumni'}), 400
    
    success = User.delete_user(user_id)
    
    if success:
        return jsonify({'success': True, 'message': 'Alumni rejected'}), 200
    else:
        return jsonify({'success': False, 'message': 'Operation failed'}), 500

@admin_bp.route('/reported-content', methods=['GET'])
@check_admin
def get_reported_content():
    """Get reported content"""
    query = """
    SELECT r.*, COUNT(r.id) as report_count, r.content_type, r.content_id
    FROM reports r
    WHERE r.resolved = 0
    GROUP BY r.content_type, r.content_id
    ORDER BY report_count DESC
    """
    
    reported = db.fetch_all(query)
    
    return jsonify({
        'success': True,
        'data': reported
    }), 200

@admin_bp.route('/delete-content/<int:content_id>', methods=['DELETE'])
@check_admin
def delete_content(content_id):
    """Delete reported content"""
    content_type = request.args.get('type', 'question')
    
    if content_type == 'question':
        query = "DELETE FROM questions WHERE id = %s"
    elif content_type == 'answer':
        query = "DELETE FROM answers WHERE id = %s"
    else:
        return jsonify({'success': False, 'message': 'Invalid content type'}), 400
    
    success = db.execute_query(query, (content_id,))
    
    if success:
        # Mark reports as resolved
        db.execute_query(
            "UPDATE reports SET resolved = 1 WHERE content_id = %s AND content_type = %s",
            (content_id, content_type)
        )
        return jsonify({'success': True, 'message': 'Content deleted'}), 200
    else:
        return jsonify({'success': False, 'message': 'Delete failed'}), 500

@admin_bp.route('/users', methods=['GET'])
@check_admin
def get_users():
    """Get all users"""
    users = db.fetch_all("SELECT id, email, full_name, role, created_at FROM users ORDER BY created_at DESC")
    
    return jsonify({
        'success': True,
        'data': users
    }), 200

@admin_bp.route('/users/<int:user_id>', methods=['DELETE'])
@check_admin
def delete_user_admin(user_id):
    """Delete user (admin only)"""
    user = User.get_user_by_id(user_id)
    
    if not user:
        return jsonify({'success': False, 'message': 'User not found'}), 404
    
    success = User.delete_user(user_id)
    
    if success:
        return jsonify({'success': True, 'message': 'User deleted'}), 200
    else:
        return jsonify({'success': False, 'message': 'Delete failed'}), 500
