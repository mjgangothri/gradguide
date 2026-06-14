# GradGuide - Quick Start Guide

## 🚀 5-Minute Setup

### Step 1: Database Setup (2 minutes)

```bash
# Open MySQL
mysql -u root -p

# Create database and tables
SOURCE database/schema.sql;

# Exit
EXIT;
```

### Step 2: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo JWT_SECRET_KEY=dev-secret-key > .env
echo MYSQL_HOST=localhost >> .env
echo MYSQL_USER=root >> .env
echo MYSQL_PASSWORD=your-password >> .env
echo MYSQL_DATABASE=gradguide >> .env

# Run backend
python run.py
```

Backend will be at: **http://localhost:5000**

### Step 3: Frontend Setup (1 minute)

```bash
# Open new terminal, navigate to frontend
cd frontend

# Run HTTP server
python -m http.server 8000
```

Frontend will be at: **http://localhost:8000**

## 📱 Testing the Application

1. Open browser: **http://localhost:8000**
2. Click "Register" → Create account as Student or Alumni
3. If Alumni, wait for admin approval
4. Login with your credentials
5. Explore dashboard, ask questions, view Q&A

## 👤 Admin Access

- Email: `admin@college.edu`
- Password: `admin123`

Go to Admin Panel after login to approve alumni or manage content.

## 🔧 Common Commands

```bash
# Backend - Install new package
pip install package-name

# Backend - Add to requirements.txt
pip freeze > requirements.txt

# Database - Login
mysql -u root -p

# Database - Run SQL file
mysql -u root -p gradguide < database/schema.sql

# Frontend - Alternative server (Node.js)
npx http-server frontend -p 8000
```

## ⚠️ Common Issues

| Issue | Solution |
|-------|----------|
| Database connection error | Check MySQL is running, verify .env credentials |
| CORS error | Ensure both frontend and backend are running |
| Port already in use | Change port: `python -m http.server 9000` |
| "Module not found" | Run `pip install -r requirements.txt` in virtual env |
| Login not working | Clear browser storage, check admin approval (alumni) |

## 📚 File Reference

| File | Purpose |
|------|---------|
| `frontend/index.html` | Landing page |
| `frontend/dashboard.html` | Main application |
| `frontend/js/api.js` | API calls |
| `backend/run.py` | Start backend |
| `backend/routes/*.py` | API endpoints |
| `database/schema.sql` | Database tables |
| `README.md` | Full documentation |

## 🎯 Next Steps

1. **Customize**: Edit frontend HTML/CSS for your college branding
2. **Add Fields**: Modify database schema for additional user fields
3. **Deploy**: Push to Heroku/Render (backend) and Vercel/Netlify (frontend)
4. **Extend**: Add email notifications, video calls, etc.

## 📞 Need Help?

- Check `README.md` for detailed documentation
- Check `DEVELOPER_GUIDE.md` for development tips
- Review `database/schema.sql` for database structure
- Check browser console (F12) for frontend errors
- Check terminal for backend errors

---

**Happy coding! 🎓**
