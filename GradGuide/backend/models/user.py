from datetime import datetime
from app import db

class User:
    """User model"""
    
    @staticmethod
    def create_user(email, full_name, password_hash, role, **kwargs):
        """Create a new user"""
        query = """
        INSERT INTO users (email, full_name, password_hash, role, branch, year, 
                          graduation_year, company, position, verified, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
        """
        
        params = [
            email,
            full_name,
            password_hash,
            role,
            kwargs.get('branch'),
            kwargs.get('year'),
            kwargs.get('graduation_year'),
            kwargs.get('company'),
            kwargs.get('position'),
            1 if role == 'admin' else 0
        ]
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_user_by_email(email):
        """Get user by email"""
        query = "SELECT * FROM users WHERE email = %s"
        return db.fetch_one(query, (email,))
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        query = "SELECT * FROM users WHERE id = %s"
        return db.fetch_one(query, (user_id,))
    
    @staticmethod
    def update_user(user_id, **kwargs):
        """Update user profile"""
        allowed_fields = ['full_name', 'bio', 'branch', 'year', 'interests',
                         'company', 'position', 'expertise', 'availability']
        
        set_clause = []
        params = []
        
        for field, value in kwargs.items():
            if field in allowed_fields:
                set_clause.append(f"{field} = %s")
                params.append(value)
        
        if not set_clause:
            return False
        
        query = f"UPDATE users SET {', '.join(set_clause)}, updated_at = NOW() WHERE id = %s"
        params.append(user_id)
        
        return db.execute_query(query, params)
    
    @staticmethod
    def get_all_alumni(filters=None):
        """Get all verified alumni"""
        query = "SELECT * FROM users WHERE role = 'alumni' AND verified = 1"
        
        if filters:
            if 'company' in filters:
                query += f" AND company LIKE '%{filters['company']}%'"
            if 'domain' in filters:
                query += f" AND expertise LIKE '%{filters['domain']}%'"
        
        query += " ORDER BY created_at DESC"
        return db.fetch_all(query)
    
    @staticmethod
    def get_pending_alumni():
        """Get pending alumni approval"""
        query = "SELECT * FROM users WHERE role = 'alumni' AND verified = 0 ORDER BY created_at DESC"
        return db.fetch_all(query)
    
    @staticmethod
    def approve_alumni(user_id):
        """Approve alumni"""
        query = "UPDATE users SET verified = 1, updated_at = NOW() WHERE id = %s"
        return db.execute_query(query, (user_id,))
    
    @staticmethod
    def delete_user(user_id):
        """Delete user"""
        query = "DELETE FROM users WHERE id = %s"
        return db.execute_query(query, (user_id,))
