# GradGuide - Student-Alumni Interaction Platform

A web-based platform designed to bridge the gap between current students and alumni for career guidance, doubt resolution, and mentorship.

## 🎯 Features

### Core Features
- **User Authentication**: Secure login/registration for Students, Alumni, and Admin
- **Q&A System**: Students can ask questions, alumni provide answers
- **User Profiles**: Customizable profiles for students and alumni
- **Feed/Dashboard**: Reverse-chronological view of questions and answers
- **Search & Filter**: Find alumni by company/domain, search questions by tags
- **Admin Panel**: Approve alumni, moderate content, manage users

### Additional Features
- **Mentorship System**: Students can request mentorship from alumni
- **Helpful Marking**: Vote on useful answers
- **Content Moderation**: Report inappropriate content
- **User Statistics**: Track questions asked, answers given, helpful votes

## 🛠 Tech Stack

- **Frontend**: HTML, CSS, JavaScript
  - Responsive UI for profiles, feeds, and forms
  - Single Page Application (SPA) architecture
  
- **Backend**: Python Flask
  - RESTful API endpoints
  - JWT authentication
  - Role-based access control
  
- **Database**: MySQL
  - Relational schema for users, questions, answers, mentorships
  - Optimized indices for performance

## 📋 Project Structure

```
GradGuide/
├── frontend/
│   ├── index.html              # Home page
│   ├── login.html              # Login page
│   ├── register.html           # Registration page
│   ├── dashboard.html          # Main dashboard
│   ├── profile.html            # User profile
│   ├── qa.html                 # Q&A page
│   ├── admin.html              # Admin panel
│   ├── css/
│   │   └── style.css           # Responsive styles
│   ├── js/
│   │   ├── api.js              # API calls
│   │   ├── auth.js             # Authentication logic
│   │   └── main.js             # Main application logic
│   └── assets/                 # Images, icons, etc.
│
├── backend/
│   ├── run.py                  # Flask app entry point
│   ├── config.py               # Configuration
│   ├── requirements.txt        # Python dependencies
│   ├── app/
│   │   └── __init__.py         # Database connection
│   ├── models/
│   │   ├── user.py             # User model
│   │   ├── question.py         # Question/Answer models
│   │   └── answer.py           # Mentorship/Report models
│   └── routes/
│       ├── auth.py             # Authentication endpoints
│       ├── users.py            # User endpoints
│       ├── questions.py        # Q&A endpoints
│       └── admin.py            # Admin endpoints
│
├── database/
│   └── schema.sql              # Database schema
│
└── README.md                   # This file
```

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.8+
- MySQL 5.7+
- Node.js (optional, for development server)

### 1. Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Create database and tables
SOURCE database/schema.sql;

# Create .env file with database credentials
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo JWT_SECRET_KEY=your-secret-key > .env
echo MYSQL_HOST=localhost >> .env
echo MYSQL_USER=root >> .env
echo MYSQL_PASSWORD=your-password >> .env
echo MYSQL_DATABASE=gradguide >> .env

# Run Flask app
python run.py
```

The backend will be available at `http://localhost:5000`

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Update API_BASE_URL in js/api.js if needed
# API_BASE_URL = 'http://localhost:5000/api'

# Serve frontend (use any HTTP server)
# Option 1: Python
python -m http.server 8000

# Option 2: Node.js http-server
npx http-server

# Option 3: Visual Studio Code Live Server extension
```

The frontend will be available at `http://localhost:8000` (or your configured port)

## 🔑 Default Admin Account

- Email: `admin@college.edu`
- Password: `admin123`

**Note**: Change these credentials in production!

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/verify-token` - Verify JWT token

### Users
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update user profile
- `GET /api/users/<user_id>` - Get user by ID

### Questions
- `GET /api/questions` - Get all questions
- `GET /api/questions/<id>` - Get question by ID
- `POST /api/questions` - Create question
- `PUT /api/questions/<id>` - Update question
- `DELETE /api/questions/<id>` - Delete question

### Answers
- `GET /api/questions/<id>/answers` - Get answers
- `POST /api/questions/<id>/answers` - Create answer
- `PUT /api/answers/<id>` - Update answer
- `DELETE /api/answers/<id>` - Delete answer
- `POST /api/answers/<id>/helpful` - Mark as helpful

### Admin
- `GET /api/admin/stats` - Get dashboard stats
- `GET /api/admin/pending-alumni` - Get pending alumni
- `POST /api/admin/approve-alumni/<id>` - Approve alumni
- `GET /api/admin/reported-content` - Get reported content
- `DELETE /api/admin/delete-content/<id>` - Delete content

## 🚀 Deployment

### Deploy Backend (Heroku/Render)

```bash
# Create Procfile
echo "web: python run.py" > Procfile

# Push to GitHub, connect to Heroku/Render
# Set environment variables in platform dashboard
```

### Deploy Frontend (Vercel/Netlify)

```bash
# Frontend is static HTML/CSS/JS, can be deployed anywhere
# Update API_BASE_URL to production backend URL
```

## 📝 Environment Variables

Create `.env` file in the backend directory:

```
JWT_SECRET_KEY=your-secret-key-change-in-production
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your-password
MYSQL_DATABASE=gradguide
MYSQL_PORT=3306
FLASK_ENV=development
```

## 🔒 Security Notes

1. Change JWT_SECRET_KEY in production
2. Use HTTPS in production
3. Implement rate limiting
4. Validate all user inputs
5. Use strong passwords
6. Implement CORS properly for production domain

## 📚 Future Enhancements

- [ ] Email verification and notifications
- [ ] Advanced search with Elasticsearch
- [ ] Real-time notifications with WebSockets
- [ ] Resume feedback system
- [ ] Video call integration for mentorship
- [ ] Mobile app (React Native/Flutter)
- [ ] Analytics dashboard
- [ ] AI-powered question suggestions

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📧 Support

For issues or questions, please create an issue on GitHub or contact the development team.

---

**Built with ❤️ for students and alumni**
