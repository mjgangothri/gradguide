// Authentication Helper Functions

function setToken(token) {
    localStorage.setItem('token', token);
}

function getToken() {
    return localStorage.getItem('token');
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = 'index.html';
}

function isLoggedIn() {
    return !!getToken();
}

function getCurrentUser() {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
}

function setCurrentUser(user) {
    localStorage.setItem('user', JSON.stringify(user));
}

// Login Form Handler
document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            const messageDiv = document.getElementById('loginMessage');
            
            try {
                const response = await login(email, password);
                
                if (response.success) {
                    setToken(response.token);
                    setCurrentUser(response.user);
                    messageDiv.className = 'form-message success';
                    messageDiv.textContent = 'Login successful!';
                    setTimeout(() => {
                        window.location.href = 'dashboard.html';
                    }, 1000);
                } else {
                    messageDiv.className = 'form-message error';
                    messageDiv.textContent = response.message || 'Login failed';
                }
            } catch (error) {
                messageDiv.className = 'form-message error';
                messageDiv.textContent = 'Login error: ' + error.message;
            }
        });
    }

    // Register Form Handler
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const role = document.getElementById('userRole').value;
            const fullName = document.getElementById('fullName').value;
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            const confirmPassword = document.getElementById('confirmPassword').value;
            const messageDiv = document.getElementById('registerMessage');
            
            if (password !== confirmPassword) {
                messageDiv.className = 'form-message error';
                messageDiv.textContent = 'Passwords do not match. Please check and try again.';
                return;
            }
            
            const userData = {
                role,
                full_name: fullName,
                email,
                password
            };

            // Add role-specific fields
            if (role === 'student') {
                userData.branch = document.getElementById('branch').value;
                userData.year = document.getElementById('year').value;
            } else if (role === 'alumni') {
                userData.graduation_year = document.getElementById('graduationYear').value;
                userData.company = document.getElementById('company').value;
                userData.position = document.getElementById('position').value;
            }

            try {
                const response = await register(userData);
                
                if (response.success) {
                    messageDiv.className = 'form-message success';
                    messageDiv.textContent = 'Registration successful! Redirecting to login...';
                    setTimeout(() => {
                        window.location.href = 'login.html';
                    }, 1500);
                } else {
                    messageDiv.className = 'form-message error';
                    messageDiv.textContent = response.message || 'Registration failed';
                }
            } catch (error) {
                messageDiv.className = 'form-message error';
                messageDiv.textContent = 'Registration error: ' + error.message;
            }
        });
    }
});

// Check authentication on protected pages
function checkAuth() {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return false;
    }
    return true;
}

// Load user info in navbar/sidebar
function loadUserInfo() {
    const user = getCurrentUser();
    if (user) {
        const userNameElements = document.querySelectorAll('#userName, #profileName');
        const userRoleElements = document.querySelectorAll('#userRole, #profileRole');
        
        userNameElements.forEach(el => el.textContent = user.fullName || 'User');
        userRoleElements.forEach(el => el.textContent = user.role.charAt(0).toUpperCase() + user.role.slice(1));

        // Show admin link if admin
        if (user.role === 'admin') {
            const adminLink = document.getElementById('adminLink');
            if (adminLink) adminLink.style.display = 'block';
        }

        // Show/hide alumni-specific links
        if (user.role === 'alumni') {
            const myAnswersLink = document.getElementById('myAnswersLink');
            if (myAnswersLink) myAnswersLink.style.display = 'block';
        }
    }
}

// Call loadUserInfo when page loads
document.addEventListener('DOMContentLoaded', function() {
    if (isLoggedIn()) {
        loadUserInfo();
    }
});
