from app import db
from datetime import datetime

class Mentorship:
    """Mentorship model"""
    
    @staticmethod
    def create_mentorship(student_id, mentor_id, message=None):
        """Create a mentorship request"""
        query = """
        INSERT INTO mentorships (student_id, mentor_id, message, status, created_at)
        VALUES (%s, %s, %s, 'pending', NOW())
        """
        params = [student_id, mentor_id, message]
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_mentorships(user_id, role=None):
        """Get mentorships for a user"""
        if role == 'student':
            query = """
            SELECT m.*, u.full_name as mentor_name, u.company, u.position
            FROM mentorships m
            LEFT JOIN users u ON m.mentor_id = u.id
            WHERE m.student_id = %s
            ORDER BY m.created_at DESC
            """
        else:  # alumni
            query = """
            SELECT m.*, u.full_name as student_name, u.branch, u.year
            FROM mentorships m
            LEFT JOIN users u ON m.student_id = u.id
            WHERE m.mentor_id = %s
            ORDER BY m.created_at DESC
            """
        
        return db.fetch_all(query, (user_id,))
    
    @staticmethod
    def update_mentorship_status(mentorship_id, status):
        """Update mentorship status"""
        query = "UPDATE mentorships SET status = %s, updated_at = NOW() WHERE id = %s"
        return db.execute_query(query, (status, mentorship_id))

class Report:
    """Report model for content moderation"""
    
    @staticmethod
    def create_report(reporter_id, content_type, content_id, reason):
        """Create a content report"""
        query = """
        INSERT INTO reports (reporter_id, content_type, content_id, reason, created_at)
        VALUES (%s, %s, %s, %s, NOW())
        """
        params = [reporter_id, content_type, content_id, reason]
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_reported_content():
        """Get all reported content"""
        query = """
        SELECT r.*, COUNT(r.id) as report_count
        FROM reports r
        WHERE r.resolved = 0
        GROUP BY r.content_type, r.content_id
        ORDER BY report_count DESC
        """
        return db.fetch_all(query)
    
    @staticmethod
    def resolve_report(content_id, content_type):
        """Mark report as resolved"""
        query = "UPDATE reports SET resolved = 1 WHERE content_id = %s AND content_type = %s"
        return db.execute_query(query, (content_id, content_type))
