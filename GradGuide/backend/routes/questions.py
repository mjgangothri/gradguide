from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity  # type: ignore[import]
from models.question import Question, Answer
from models.user import User

questions_bp = Blueprint('questions', __name__)

@questions_bp.route('', methods=['GET'])
def get_questions():
    """Get all questions with pagination and filters"""
    limit = request.args.get('limit', 20, type=int)
    offset = request.args.get('offset', 0, type=int)
    
    filters = {}
    if request.args.get('search'):
        filters['search'] = request.args.get('search')
    if request.args.get('tag'):
        filters['tag'] = request.args.get('tag')
    if request.args.get('user_id'):
        filters['user_id'] = request.args.get('user_id', type=int)
    
    questions = Question.get_all_questions(limit, offset, filters)
    
    return jsonify({
        'success': True,
        'data': questions,
        'count': len(questions)
    }), 200

@questions_bp.route('/<int:question_id>', methods=['GET'])
def get_question(question_id):
    """Get single question"""
    question = Question.get_question_by_id(question_id)
    
    if not question:
        return jsonify({'success': False, 'message': 'Question not found'}), 404
    
    return jsonify({'success': True, 'data': question}), 200

@questions_bp.route('', methods=['POST'])
@jwt_required()
def create_question():
    """Create a new question"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    title = data.get('title')
    description = data.get('description')
    tags = data.get('tags', [])
    
    if not title or not description:
        return jsonify({'success': False, 'message': 'Title and description required'}), 400
    
    question_id = Question.create_question(user_id, title, description, tags)
    
    if question_id:
        return jsonify({
            'success': True,
            'message': 'Question created',
            'question_id': question_id
        }), 201
    else:
        return jsonify({'success': False, 'message': 'Failed to create question'}), 500

@questions_bp.route('/<int:question_id>', methods=['PUT'])
@jwt_required()
def update_question(question_id):
    """Update question"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    question = Question.get_question_by_id(question_id)
    
    if not question:
        return jsonify({'success': False, 'message': 'Question not found'}), 404
    
    if question['user_id'] != user_id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    success = Question.update_question(question_id, **data)
    
    if success:
        return jsonify({'success': True, 'message': 'Question updated'}), 200
    else:
        return jsonify({'success': False, 'message': 'Update failed'}), 500

@questions_bp.route('/<int:question_id>', methods=['DELETE'])
@jwt_required()
def delete_question(question_id):
    """Delete question"""
    user_id = get_jwt_identity()
    question = Question.get_question_by_id(question_id)
    
    if not question:
        return jsonify({'success': False, 'message': 'Question not found'}), 404
    
    if question['user_id'] != user_id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    success = Question.delete_question(question_id)
    
    if success:
        return jsonify({'success': True, 'message': 'Question deleted'}), 200
    else:
        return jsonify({'success': False, 'message': 'Delete failed'}), 500

# Answer endpoints
@questions_bp.route('/<int:question_id>/answers', methods=['GET'])
def get_answers(question_id):
    """Get answers for a question"""
    answers = Answer.get_answers_by_question(question_id)
    
    return jsonify({
        'success': True,
        'data': answers,
        'count': len(answers)
    }), 200

@questions_bp.route('/<int:question_id>/answers', methods=['POST'])
@jwt_required()
def create_answer(question_id):
    """Create an answer"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    question = Question.get_question_by_id(question_id)
    if not question:
        return jsonify({'success': False, 'message': 'Question not found'}), 404
    
    content = data.get('content')
    if not content:
        return jsonify({'success': False, 'message': 'Content required'}), 400
    
    # Check user role - only alumni can answer
    user = User.get_user_by_id(user_id)
    if user['role'] not in ['alumni', 'admin']:
        return jsonify({'success': False, 'message': 'Only alumni can answer questions'}), 403
    
    answer_id = Answer.create_answer(question_id, user_id, content)
    
    if answer_id:
        return jsonify({
            'success': True,
            'message': 'Answer created',
            'answer_id': answer_id
        }), 201
    else:
        return jsonify({'success': False, 'message': 'Failed to create answer'}), 500

@questions_bp.route('/answers/<int:answer_id>', methods=['PUT'])
@jwt_required()
def update_answer(answer_id):
    """Update answer"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Get answer from database
    from app import db
    answer = db.fetch_one("SELECT * FROM answers WHERE id = %s", (answer_id,))
    
    if not answer:
        return jsonify({'success': False, 'message': 'Answer not found'}), 404
    
    if answer['user_id'] != user_id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    success = Answer.update_answer(answer_id, data.get('content'))
    
    if success:
        return jsonify({'success': True, 'message': 'Answer updated'}), 200
    else:
        return jsonify({'success': False, 'message': 'Update failed'}), 500

@questions_bp.route('/answers/<int:answer_id>', methods=['DELETE'])
@jwt_required()
def delete_answer(answer_id):
    """Delete answer"""
    user_id = get_jwt_identity()
    
    # Get answer from database
    from app import db
    answer = db.fetch_one("SELECT * FROM answers WHERE id = %s", (answer_id,))
    
    if not answer:
        return jsonify({'success': False, 'message': 'Answer not found'}), 404
    
    if answer['user_id'] != user_id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    success = Answer.delete_answer(answer_id)
    
    if success:
        return jsonify({'success': True, 'message': 'Answer deleted'}), 200
    else:
        return jsonify({'success': False, 'message': 'Delete failed'}), 500

@questions_bp.route('/answers/<int:answer_id>/helpful', methods=['POST'])
@jwt_required()
def mark_helpful(answer_id):
    """Mark answer as helpful"""
    user_id = get_jwt_identity()
    
    success = Answer.mark_helpful(answer_id, user_id)
    
    if success:
        return jsonify({'success': True, 'message': 'Marked as helpful'}), 200
    else:
        return jsonify({'success': False, 'message': 'Operation failed'}), 500
