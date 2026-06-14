// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// API Helper Functions
async function apiCall(endpoint, method = 'GET', data = null) {
    const token = localStorage.getItem('token');
    const headers = {
        'Content-Type': 'application/json'
    };
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    const options = {
        method: method,
        headers: headers
    };

    if (data) {
        options.body = JSON.stringify(data);
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        
        const contentType = response.headers.get('content-type');
        const responseText = await response.text();

        if (!response.ok) {
            if (response.status === 401) {
                localStorage.removeItem('token');
                window.location.href = 'login.html';
            }
            let errorMessage = `HTTP error! status: ${response.status}`;
            if (contentType && contentType.includes('application/json')) {
                try {
                    const errorJson = JSON.parse(responseText);
                    if (errorJson.message) {
                        errorMessage = errorJson.message;
                    }
                } catch (_) {
                    // ignore parse failure
                }
            } else if (responseText) {
                errorMessage = responseText;
            }
            throw new Error(errorMessage);
        }

        if (contentType && contentType.includes('application/json')) {
            return JSON.parse(responseText);
        }
        return null;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// Auth API Calls
async function login(email, password) {
    return apiCall('/auth/login', 'POST', { email, password });
}

async function register(userData) {
    return apiCall('/auth/register', 'POST', userData);
}

// User API Calls
async function getProfile() {
    return apiCall('/users/profile');
}

async function updateProfile(profileData) {
    return apiCall('/users/profile', 'PUT', profileData);
}

async function getUserById(userId) {
    return apiCall(`/users/${userId}`);
}

// Question API Calls
async function getQuestions(filters = {}) {
    const queryParams = new URLSearchParams(filters).toString();
    return apiCall(`/questions${queryParams ? '?' + queryParams : ''}`);
}

async function getQuestion(questionId) {
    return apiCall(`/questions/${questionId}`);
}

async function createQuestion(questionData) {
    return apiCall('/questions', 'POST', questionData);
}

async function updateQuestion(questionId, questionData) {
    return apiCall(`/questions/${questionId}`, 'PUT', questionData);
}

async function deleteQuestion(questionId) {
    return apiCall(`/questions/${questionId}`, 'DELETE');
}

// Answer API Calls
async function getAnswers(questionId) {
    return apiCall(`/questions/${questionId}/answers`);
}

async function createAnswer(questionId, answerData) {
    return apiCall(`/questions/${questionId}/answers`, 'POST', answerData);
}

async function updateAnswer(answerId, answerData) {
    return apiCall(`/answers/${answerId}`, 'PUT', answerData);
}

async function deleteAnswer(answerId) {
    return apiCall(`/answers/${answerId}`, 'DELETE');
}

async function markHelpful(answerId) {
    return apiCall(`/answers/${answerId}/helpful`, 'POST');
}

// Alumni API Calls
async function getAlumni(filters = {}) {
    const queryParams = new URLSearchParams(filters).toString();
    return apiCall(`/alumni${queryParams ? '?' + queryParams : ''}`);
}

async function requestMentorship(alumniId, message) {
    return apiCall('/mentorships', 'POST', { alumniId, message });
}

async function getMentorships() {
    return apiCall('/mentorships');
}

// Admin API Calls
async function getPendingAlumni() {
    return apiCall('/admin/pending-alumni');
}

async function approveAlumni(userId) {
    return apiCall(`/admin/approve-alumni/${userId}`, 'POST');
}

async function rejectAlumni(userId) {
    return apiCall(`/admin/reject-alumni/${userId}`, 'POST');
}

async function getReportedContent() {
    return apiCall('/admin/reported-content');
}

async function deleteContent(contentId) {
    return apiCall(`/admin/delete-content/${contentId}`, 'DELETE');
}

async function getAdminStats() {
    return apiCall('/admin/stats');
}

async function getAllUsers() {
    return apiCall('/admin/users');
}

async function deleteUser(userId) {
    return apiCall(`/admin/users/${userId}`, 'DELETE');
}
