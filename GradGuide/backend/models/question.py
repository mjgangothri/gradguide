from app import db
from datetime import datetime

class Question:
    """Question model"""
    
    @staticmethod
    def create_question(user_id, title, description, tags=None):
        """Create a new question"""
        query = """
        INSERT INTO questions (user_id, title, description, tags, created_at, updated_at)
        VALUES (%s, %s, %s, %s, NOW(), NOW())
        """
        
        tags_str = ','.join(tags) if tags else ''
        params = [user_id, title, description, tags_str]
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_question_by_id(question_id):
        """Get question by ID"""
        query = """
        SELECT q.*, u.full_name as asker_name, COUNT(DISTINCT a.id) as answer_count,
               COALESCE(SUM(a.helpful_count), 0) as total_helpful
        FROM questions q
        LEFT JOIN users u ON q.user_id = u.id
        LEFT JOIN answers a ON q.id = a.question_id
        WHERE q.id = %s
        GROUP BY q.id
        """
        return db.fetch_one(query, (question_id,))
    
    @staticmethod
    def get_all_questions(limit=20, offset=0, filters=None):
        """Get all questions with pagination"""
        query = """
        SELECT q.*, u.full_name as asker_name,
               COUNT(DISTINCT a.id) as answer_count,
               COUNT(DISTINCT v.id) as view_count
        FROM questions q
        LEFT JOIN users u ON q.user_id = u.id
        LEFT JOIN answers a ON q.id = a.question_id
        LEFT JOIN question_views v ON q.id = v.question_id
        WHERE 1=1
        """
        
        params = []
        
        if filters:
            if 'search' in filters:
                query += " AND (q.title LIKE %s OR q.description LIKE %s)"
                search_term = f"%{filters['search']}%"
                params.extend([search_term, search_term])
            
            if 'tag' in filters:
                query += " AND q.tags LIKE %s"
                params.append(f"%{filters['tag']}%")
            
            if 'user_id' in filters:
                query += " AND q.user_id = %s"
                params.append(filters['user_id'])
        
        query += " GROUP BY q.id ORDER BY q.created_at DESC LIMIT %s OFFSET %s"
        params.extend([limit, offset])
        
        return db.fetch_all(query, params)
    
    @staticmethod
    def update_question(question_id, **kwargs):
        """Update question"""
        allowed_fields = ['title', 'description', 'tags']
        
        set_clause = []
        params = []
        
        for field, value in kwargs.items():
            if field in allowed_fields:
                set_clause.append(f"{field} = %s")
                params.append(value)
        
        if not set_clause:
            return False
        
        query = f"UPDATE questions SET {', '.join(set_clause)}, updated_at = NOW() WHERE id = %s"
        params.append(question_id)
        
        return db.execute_query(query, params)
    
    @staticmethod
    def delete_question(question_id):
        """Delete question"""
        query = "DELETE FROM questions WHERE id = %s"
        return db.execute_query(query, (question_id,))
    
    @staticmethod
    def record_view(question_id, user_id):
        """Record a question view"""
        query = """
        INSERT INTO question_views (question_id, user_id, created_at)
        VALUES (%s, %s, NOW())
        """
        return db.execute_query(query, (question_id, user_id))

class Answer:
    """Answer model"""
    
    @staticmethod
    def create_answer(question_id, user_id, content):
        """Create a new answer"""
        query = """
        INSERT INTO answers (question_id, user_id, content, created_at, updated_at)
        VALUES (%s, %s, %s, NOW(), NOW())
        """
        params = [question_id, user_id, content]
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_answers_by_question(question_id):
        """Get all answers for a question"""
        query = """
        SELECT a.*, u.full_name as responder_name, u.company, u.position,
               COUNT(DISTINCT h.id) as helpful_count
        FROM answers a
        LEFT JOIN users u ON a.user_id = u.id
        LEFT JOIN answer_helpful h ON a.id = h.answer_id
        WHERE a.question_id = %s
        GROUP BY a.id
        ORDER BY helpful_count DESC, a.created_at ASC
        """
        return db.fetch_all(query, (question_id,))
    
    @staticmethod
    def update_answer(answer_id, content):
        """Update answer"""
        query = "UPDATE answers SET content = %s, updated_at = NOW() WHERE id = %s"
        return db.execute_query(query, (content, answer_id))
    
    @staticmethod
    def delete_answer(answer_id):
        """Delete answer"""
        query = "DELETE FROM answers WHERE id = %s"
        return db.execute_query(query, (answer_id,))
    
    @staticmethod
    def mark_helpful(answer_id, user_id):
        """Mark answer as helpful"""
        query = """
        INSERT INTO answer_helpful (answer_id, user_id, created_at)
        VALUES (%s, %s, NOW())
        ON DUPLICATE KEY UPDATE updated_at = NOW()
        """
        return db.execute_query(query, (answer_id, user_id))
