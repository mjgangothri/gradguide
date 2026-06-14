# GradGuide Platform - Developer Guide

## Project Overview

GradGuide is a student-alumni interaction platform with the following architecture:

### Frontend (HTML/CSS/JS)
- Single Page Application (SPA)
- HTML files for different pages (index, login, register, dashboard, etc.)
- CSS for responsive design
- JavaScript for API integration and UI logic

### Backend (Python Flask)
- RESTful API with JWT authentication
- Role-based access control (Student, Alumni, Admin)
- Database models for Users, Questions, Answers, Mentorships

### Database (MySQL)
- Relational schema with proper indexing
- User profiles, questions, answers, mentorships, reports

## Getting Started

### 1. Clone and Setup

```bash
# Navigate to project
cd GradGuide

# Setup backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 2. Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Execute schema
SOURCE ../database/schema.sql;
```

### 3. Configure Environment

Create `backend/.env`:
```
JWT_SECRET_KEY=dev-secret-key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=gradguide
FLASK_ENV=development
```

### 4. Run Backend

```bash
cd backend
python run.py
```

### 5. Run Frontend

```bash
cd frontend
# Use any HTTP server
python -m http.server 8000
```

## API Documentation

### Authentication Flow

1. **Register**: POST `/api/auth/register`
   - Create new user account
   - Role: student or alumni

2. **Login**: POST `/api/auth/login`
   - Returns JWT token
   - Token stored in localStorage

3. **Verify**: POST `/api/auth/verify-token`
   - Verify token validity
   - Check user role

### User Management

- **Get Profile**: GET `/api/users/profile`
- **Update Profile**: PUT `/api/users/profile`
- **Get User**: GET `/api/users/<id>`

### Q&A System

- **Get Questions**: GET `/api/questions?limit=20&offset=0`
- **Get Question**: GET `/api/questions/<id>`
- **Create Question**: POST `/api/questions`
- **Get Answers**: GET `/api/questions/<id>/answers`
- **Create Answer**: POST `/api/questions/<id>/answers`
- **Mark Helpful**: POST `/api/answers/<id>/helpful`

### Admin Functions

- **Get Stats**: GET `/api/admin/stats`
- **Get Pending Alumni**: GET `/api/admin/pending-alumni`
- **Approve Alumni**: POST `/api/admin/approve-alumni/<id>`
- **Get Reported Content**: GET `/api/admin/reported-content`
- **Delete Content**: DELETE `/api/admin/delete-content/<id>`

## File Organization

```
frontend/
├── index.html          # Home page
├── login.html          # Login
├── register.html       # Registration
├── dashboard.html      # Main dashboard
├── profile.html        # User profile
├── qa.html             # Q&A section
├── admin.html          # Admin panel
├── css/
│   └── style.css       # All styles
└── js/
    ├── api.js          # API functions
    ├── auth.js         # Auth handlers
    └── main.js         # Main logic

backend/
├── run.py              # Entry point
├── config.py           # Configuration
├── app/
│   └── __init__.py     # Database setup
├── models/
│   ├── user.py
│   ├── question.py
│   └── answer.py
└── routes/
    ├── auth.py
    ├── users.py
    ├── questions.py
    └── admin.py
```

## Key Functions

### Frontend (JavaScript)

- `apiCall()` - Generic API request handler
- `login()` - User login
- `register()` - User registration
- `loadFeed()` - Load Q&A feed
- `createQuestion()` - Post new question
- `createAnswer()` - Post answer
- `checkAuth()` - Check if user is logged in

### Backend (Python)

- `User.create_user()` - Create new user
- `User.get_user_by_email()` - Fetch user
- `Question.create_question()` - Create question
- `Question.get_all_questions()` - Fetch questions
- `Answer.create_answer()` - Post answer

## Database Schema

### users
- id, email (unique), full_name, password_hash
- role (student/alumni/admin)
- Student: branch, year, interests
- Alumni: graduation_year, company, position, expertise, availability
- verified (boolean), created_at, updated_at

### questions
- id, user_id, title, description, tags
- created_at, updated_at

### answers
- id, question_id, user_id, content
- helpful_count, created_at, updated_at

### mentorships
- id, student_id, mentor_id, message
- status (pending/accepted/rejected), created_at

### reports
- id, reporter_id, content_type, content_id, reason
- resolved (boolean)

## Common Tasks

### Add New Endpoint

1. Create route function in `backend/routes/*.py`
2. Add JWT decorator if authentication needed
3. Add database query in model
4. Call from frontend `js/main.js`

### Add New Database Table

1. Update `database/schema.sql`
2. Create model in `backend/models/`
3. Add model methods
4. Create API endpoints
5. Add frontend functionality

### Debug Issues

- Frontend: Check browser console (F12)
- Backend: Check Flask terminal output
- Database: Use MySQL Workbench or command line
- API: Use Postman or curl to test endpoints

## Testing

```bash
# Test backend API
curl -X GET http://localhost:5000/api/health

# Test authentication
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@college.edu","password":"password123"}'
```

## Troubleshooting

### Database Connection Error
- Check MySQL is running
- Verify credentials in `.env`
- Check database name in schema

### CORS Error
- Update `CORS_ORIGINS` in config.py
- Ensure frontend and backend URLs are allowed

### JWT Token Error
- Clear localStorage and login again
- Check token expiration in config.py
- Verify JWT_SECRET_KEY in .env

### CSS/JS Not Loading
- Clear browser cache (Ctrl+Shift+Del)
- Check file paths in HTML
- Verify HTTP server is running

## Performance Tips

1. Add pagination to large queries
2. Use database indices effectively
3. Implement caching for frequent queries
4. Minimize frontend bundle size
5. Use async operations in backend

## Security Checklist

- [ ] Change JWT_SECRET_KEY in production
- [ ] Use HTTPS in production
- [ ] Validate all inputs
- [ ] Implement rate limiting
- [ ] Hash passwords (bcrypt/werkzeug)
- [ ] Use prepared statements for SQL
- [ ] Enable CORS properly
- [ ] Implement content security policy

## Next Steps

1. Deploy backend to Render/Heroku
2. Deploy frontend to Vercel/Netlify
3. Add email notifications
4. Implement advanced search
5. Add analytics
6. Create mobile app
7. Set up CI/CD pipeline

---

**Questions? Check the README.md or create an issue!**
