// Main Application Logic

// Dashboard Functions
function loadFeed() {
    const feedContent = document.getElementById('feedContent');
    const myQuestionsContent = document.getElementById('myQuestionsContent');
    const myAnswersContent = document.getElementById('myAnswersContent');

    if (feedContent) feedContent.style.display = 'block';
    if (myQuestionsContent) myQuestionsContent.style.display = 'none';
    if (myAnswersContent) myAnswersContent.style.display = 'none';

    fetchAndDisplayFeed();
}

async function fetchAndDisplayFeed() {
    try {
        const questions = await getQuestions({ limit: 20 });
        const feedList = document.getElementById('feedList');

        if (!feedList) return;

        feedList.innerHTML = '';
        
        if (!questions.data || questions.data.length === 0) {
            feedList.innerHTML = '<p>No questions yet. Be the first to ask!</p>';
            return;
        }

        questions.data.forEach(question => {
            const feedItem = document.createElement('div');
            feedItem.className = 'feed-item';
            feedItem.innerHTML = `
                <h3>${escapeHtml(question.title)}</h3>
                <div class="feed-meta">
                    By <strong>${escapeHtml(question.askerName)}</strong> • ${new Date(question.createdAt).toLocaleDateString()}
                </div>
                <div class="feed-description">${escapeHtml(question.description).substring(0, 200)}...</div>
                <div class="tags">
                    ${question.tags.map(tag => `<span class="tag">${escapeHtml(tag)}</span>`).join('')}
                </div>
                <div style="margin-top: 1rem; color: #666; font-size: 0.9rem;">
                    ${question.answerCount} answers • ${question.viewCount} views
                </div>
            `;
            feedItem.onclick = () => viewQuestion(question.id);
            feedList.appendChild(feedItem);
        });
    } catch (error) {
        console.error('Error loading feed:', error);
        const feedList = document.getElementById('feedList');
        if (feedList) feedList.innerHTML = '<p class="error">Error loading feed</p>';
    }
}

function loadMyQuestions() {
    const feedContent = document.getElementById('feedContent');
    const myQuestionsContent = document.getElementById('myQuestionsContent');
    const myAnswersContent = document.getElementById('myAnswersContent');

    if (feedContent) feedContent.style.display = 'none';
    if (myQuestionsContent) myQuestionsContent.style.display = 'block';
    if (myAnswersContent) myAnswersContent.style.display = 'none';

    fetchAndDisplayMyQuestions();
}

async function fetchAndDisplayMyQuestions() {
    try {
        const user = getCurrentUser();
        const questions = await getQuestions({ userId: user.id });
        const myQuestionsList = document.getElementById('myQuestionsList');

        if (!myQuestionsList) return;

        myQuestionsList.innerHTML = '';
        
        if (!questions.data || questions.data.length === 0) {
            myQuestionsList.innerHTML = '<p>You haven\'t asked any questions yet.</p>';
            return;
        }

        questions.data.forEach(question => {
            const questionCard = document.createElement('div');
            questionCard.className = 'question-card';
            questionCard.innerHTML = `
                <h3 onclick="viewQuestion(${question.id})" style="cursor: pointer; color: #3498db;">${escapeHtml(question.title)}</h3>
                <div class="question-meta">${new Date(question.createdAt).toLocaleDateString()}</div>
                <div class="question-description">${escapeHtml(question.description).substring(0, 200)}...</div>
                <div class="answer-options">
                    <button class="answer-btn" onclick="viewQuestion(${question.id})">View</button>
                    <button class="delete-btn" onclick="deleteQuestionConfirm(${question.id})">Delete</button>
                </div>
            `;
            myQuestionsList.appendChild(questionCard);
        });
    } catch (error) {
        console.error('Error loading my questions:', error);
    }
}

function loadMyAnswers() {
    const feedContent = document.getElementById('feedContent');
    const myQuestionsContent = document.getElementById('myQuestionsContent');
    const myAnswersContent = document.getElementById('myAnswersContent');

    if (feedContent) feedContent.style.display = 'none';
    if (myQuestionsContent) myQuestionsContent.style.display = 'none';
    if (myAnswersContent) myAnswersContent.style.display = 'block';

    fetchAndDisplayMyAnswers();
}

async function fetchAndDisplayMyAnswers() {
    try {
        // This would be implemented based on backend API
        const myAnswersList = document.getElementById('myAnswersList');
        if (myAnswersList) myAnswersList.innerHTML = '<p>Loading your answers...</p>';
    } catch (error) {
        console.error('Error loading my answers:', error);
    }
}

function loadMentorships() {
    const feedContent = document.getElementById('feedContent');
    const mentorshipsContent = document.getElementById('mentorshipsContent');

    if (feedContent) feedContent.style.display = 'none';
    if (mentorshipsContent) mentorshipsContent.style.display = 'block';

    fetchAndDisplayMentorships();
}

async function fetchAndDisplayMentorships() {
    try {
        const mentorships = await getMentorships();
        const mentorshipList = document.getElementById('mentorshipList');

        if (!mentorshipList) return;

        mentorshipList.innerHTML = '';
        
        if (!mentorships.data || mentorships.data.length === 0) {
            mentorshipList.innerHTML = '<p>No mentorships yet. Find an alumni to connect!</p>';
            return;
        }

        mentorships.data.forEach(mentorship => {
            const mentorshipItem = document.createElement('div');
            mentorshipItem.className = 'feed-item';
            mentorshipItem.innerHTML = `
                <h3>${escapeHtml(mentorship.mentorName)}</h3>
                <p>${escapeHtml(mentorship.mentorCompany)} - ${escapeHtml(mentorship.mentorPosition)}</p>
                <p style="color: #666;">Status: <strong>${mentorship.status}</strong></p>
            `;
            mentorshipList.appendChild(mentorshipItem);
        });
    } catch (error) {
        console.error('Error loading mentorships:', error);
    }
}

function loadAlumni() {
    const feedContent = document.getElementById('feedContent');
    const alumniContent = document.getElementById('alumniContent');

    if (feedContent) feedContent.style.display = 'none';
    if (alumniContent) alumniContent.style.display = 'block';

    fetchAndDisplayAlumni();
}

async function fetchAndDisplayAlumni() {
    try {
        const alumni = await getAlumni();
        const alumniList = document.getElementById('alumniList');

        if (!alumniList) return;

        alumniList.innerHTML = '';
        
        if (!alumni.data || alumni.data.length === 0) {
            alumniList.innerHTML = '<p>No alumni available for mentorship.</p>';
            return;
        }

        alumni.data.forEach(person => {
            const alumniCard = document.createElement('div');
            alumniCard.className = 'feed-item';
            alumniCard.innerHTML = `
                <h3>${escapeHtml(person.fullName)}</h3>
                <p><strong>${escapeHtml(person.company)}</strong> • ${escapeHtml(person.position)}</p>
                <p style="color: #666;">Expertise: ${escapeHtml(person.expertise)}</p>
                <p style="color: #666;">Availability: ${person.availability}</p>
                ${person.bio ? `<p>${escapeHtml(person.bio)}</p>` : ''}
                ${person.availability !== 'not-available' ? 
                    `<button class="btn btn-sm btn-primary" onclick="requestMentorshipModal(${person.id}, '${escapeHtml(person.fullName)}')">Request Mentorship</button>` 
                    : ''}
            `;
            alumniList.appendChild(alumniCard);
        });
    } catch (error) {
        console.error('Error loading alumni:', error);
    }
}

function filterAlumni() {
    const company = document.getElementById('companyFilter').value;
    const domain = document.getElementById('domainFilter').value;
    
    fetchAndDisplayAlumni();
    // TODO: Apply filters to the fetch call
}

// Q&A Page Functions
function filterQuestions() {
    const searchValue = document.getElementById('searchQuestions').value;
    // TODO: Implement search filtering
}

function sortQuestions() {
    const sortValue = document.getElementById('sortBy').value;
    // TODO: Implement sorting
}

function filterByTag() {
    const tag = document.getElementById('filterTag').value;
    // TODO: Implement tag filtering
}

async function viewQuestion(questionId) {
    try {
        const question = await getQuestion(questionId);
        const answers = await getAnswers(questionId);
        
        const modal = document.getElementById('questionDetailModal');
        const detailDiv = document.getElementById('questionDetail');
        
        if (!modal || !detailDiv) return;

        let answersHTML = '';
        if (answers.data && answers.data.length > 0) {
            answersHTML = answers.data.map(answer => `
                <div class="answer-card">
                    <h4>${escapeHtml(answer.responderName)}</h4>
                    <p style="color: #666; font-size: 0.9rem;">${new Date(answer.createdAt).toLocaleDateString()}</p>
                    <p>${escapeHtml(answer.content)}</p>
                    <div style="margin-top: 0.5rem;">
                        <button class="btn btn-sm" onclick="markHelpfulAnswer(${answer.id})" style="background-color: #95a5a6; color: white;">👍 Helpful (${answer.helpfulCount})</button>
                        ${getCurrentUser().id === answer.responderId ? `
                            <button class="delete-btn btn-sm" onclick="deleteAnswerConfirm(${answer.id})">Delete</button>
                        ` : ''}
                    </div>
                </div>
            `).join('');
        } else {
            answersHTML = '<p>No answers yet. Be the first to answer!</p>';
        }

        const userRole = getCurrentUser().role;
        const showAnswerButton = userRole === 'alumni' || (userRole === 'student' && question.data.askerId !== getCurrentUser().id);

        detailDiv.innerHTML = `
            <h2>${escapeHtml(question.data.title)}</h2>
            <div class="feed-meta">
                By <strong>${escapeHtml(question.data.askerName)}</strong> • ${new Date(question.data.createdAt).toLocaleDateString()}
            </div>
            <p>${escapeHtml(question.data.description)}</p>
            <div class="tags">
                ${question.data.tags.map(tag => `<span class="tag">${escapeHtml(tag)}</span>`).join('')}
            </div>
            <hr style="margin: 1.5rem 0;">
            <h3>Answers (${answers.data ? answers.data.length : 0})</h3>
            ${showAnswerButton ? `
                <button class="btn btn-primary" onclick="openAnswerForm(${questionId})">Answer This Question</button>
                <div id="answerForm" style="display: none; margin-top: 1rem; padding: 1rem; background: #f9f9f9; border-radius: 5px;">
                    <textarea id="answerContent" rows="5" placeholder="Your answer..." style="width: 100%;"></textarea>
                    <div style="margin-top: 0.5rem; display: flex; gap: 0.5rem;">
                        <button class="btn btn-primary btn-sm" onclick="submitAnswer(${questionId})">Submit Answer</button>
                        <button class="btn btn-sm" onclick="cancelAnswerForm()" style="background-color: #95a5a6; color: white;">Cancel</button>
                    </div>
                </div>
            ` : ''}
            <div style="margin-top: 1rem;">
                ${answersHTML}
            </div>
        `;

        modal.style.display = 'block';
    } catch (error) {
        console.error('Error loading question:', error);
    }
}

function openAnswerForm(questionId) {
    const form = document.getElementById('answerForm');
    if (form) form.style.display = 'block';
}

function cancelAnswerForm() {
    const form = document.getElementById('answerForm');
    if (form) form.style.display = 'none';
}

async function submitAnswer(questionId) {
    const content = document.getElementById('answerContent').value;
    
    if (!content.trim()) {
        alert('Please enter your answer');
        return;
    }

    try {
        const response = await createAnswer(questionId, { content });
        if (response.success) {
            alert('Answer submitted successfully!');
            viewQuestion(questionId); // Reload the question
        }
    } catch (error) {
        console.error('Error submitting answer:', error);
        alert('Error submitting answer');
    }
}

async function markHelpfulAnswer(answerId) {
    try {
        const response = await markHelpful(answerId);
        if (response.success) {
            alert('Thank you for marking this as helpful!');
        }
    } catch (error) {
        console.error('Error marking helpful:', error);
    }
}

function closeQuestionModal() {
    const modal = document.getElementById('questionDetailModal');
    if (modal) modal.style.display = 'none';
}

// Ask Question Modal
function openAskModal() {
    const modal = document.getElementById('askModal');
    if (modal) modal.style.display = 'block';
}

function closeAskModal() {
    const modal = document.getElementById('askModal');
    if (modal) modal.style.display = 'none';
}

// Ask Question Form Handler
document.addEventListener('DOMContentLoaded', function() {
    const askForm = document.getElementById('askQuestionForm');
    if (askForm) {
        askForm.addEventListener('submit', async function(e) {
            e.preventDefault();

            // Require authentication before posting a question
            if (!isLoggedIn()) {
                alert('Please log in to post a question.');
                window.location.href = 'login.html';
                return;
            }

            const title = document.getElementById('questionTitle').value;
            const description = document.getElementById('questionDescription').value;
            const tags = document.getElementById('questionTags').value.split(',').map(t => t.trim()).filter(t => t);
            
            try {
                const response = await createQuestion({ title, description, tags });
                
                if (response.success) {
                    alert('Question posted successfully!');
                    closeAskModal();
                    askForm.reset();
                    loadFeed();
                } else {
                    alert('Error posting question');
                }
            } catch (error) {
                console.error('Error posting question:', error);
                alert('Error posting question');
            }
        });
    }
});

// Profile Page
async function loadProfileData() {
    try {
        const user = getCurrentUser();
        const profile = await getProfile();
        
        const nameFields = document.querySelectorAll('#name, #profileName');
        const bioField = document.getElementById('bio');
        
        nameFields.forEach(el => {
            if (el) el.value = profile.data.fullName;
        });
        
        if (bioField) bioField.value = profile.data.bio || '';

        if (user.role === 'student') {
            const studentProfile = document.getElementById('studentProfile');
            if (studentProfile) studentProfile.style.display = 'block';
            
            const branchField = document.getElementById('branch');
            const yearField = document.getElementById('year');
            const interestsField = document.getElementById('interests');
            
            if (branchField) branchField.value = profile.data.branch;
            if (yearField) yearField.value = profile.data.year;
            if (interestsField) interestsField.value = profile.data.interests || '';
        } else if (user.role === 'alumni') {
            const alumniProfile = document.getElementById('alumniProfile');
            if (alumniProfile) alumniProfile.style.display = 'block';
            
            const companyField = document.getElementById('company');
            const positionField = document.getElementById('position');
            const expertiseField = document.getElementById('expertise');
            const availabilityField = document.getElementById('availability');
            
            if (companyField) companyField.value = profile.data.company;
            if (positionField) positionField.value = profile.data.position;
            if (expertiseField) expertiseField.value = profile.data.expertise;
            if (availabilityField) availabilityField.value = profile.data.availability;
        }

        // Load statistics
        document.getElementById('questionsCount').textContent = profile.data.questionsCount || 0;
        document.getElementById('answersCount').textContent = profile.data.answersCount || 0;
        document.getElementById('helpfulCount').textContent = profile.data.helpfulCount || 0;
        document.getElementById('mentorshipCount').textContent = profile.data.mentorshipCount || 0;
    } catch (error) {
        console.error('Error loading profile:', error);
    }
}

// Profile Form Handler
document.addEventListener('DOMContentLoaded', function() {
    if (document.getElementById('profileForm')) {
        loadProfileData();
        
        document.getElementById('profileForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const user = getCurrentUser();
            const profileData = {
                fullName: document.getElementById('name').value,
                bio: document.getElementById('bio').value
            };

            if (user.role === 'student') {
                profileData.interests = document.getElementById('interests').value;
            } else if (user.role === 'alumni') {
                profileData.company = document.getElementById('company').value;
                profileData.position = document.getElementById('position').value;
                profileData.expertise = document.getElementById('expertise').value;
                profileData.availability = document.getElementById('availability').value;
            }

            try {
                const response = await updateProfile(profileData);
                if (response.success) {
                    alert('Profile updated successfully!');
                } else {
                    alert('Error updating profile');
                }
            } catch (error) {
                console.error('Error updating profile:', error);
                alert('Error updating profile');
            }
        });
    }
});

// Admin Panel
async function loadAdminDashboard() {
    const sections = document.querySelectorAll('.admin-section');
    sections.forEach(s => s.style.display = 'none');
    document.getElementById('adminDashboard').style.display = 'block';

    try {
        const stats = await getAdminStats();
        document.getElementById('totalUsers').textContent = stats.data.totalUsers;
        document.getElementById('pendingAlumni').textContent = stats.data.pendingAlumni;
        document.getElementById('reportedCount').textContent = stats.data.reportedContent;
        document.getElementById('totalQuestions').textContent = stats.data.totalQuestions;
    } catch (error) {
        console.error('Error loading admin dashboard:', error);
    }
}

async function loadPendingAlumni() {
    const sections = document.querySelectorAll('.admin-section');
    sections.forEach(s => s.style.display = 'none');
    document.getElementById('pendingAlumniSection').style.display = 'block';

    try {
        const pending = await getPendingAlumni();
        const list = document.getElementById('pendingAlumniList');
        
        list.innerHTML = '';
        
        if (!pending.data || pending.data.length === 0) {
            list.innerHTML = '<p>No pending alumni approvals</p>';
            return;
        }

        pending.data.forEach(user => {
            const item = document.createElement('div');
            item.className = 'user-item';
            item.innerHTML = `
                <div class="user-item-header">
                    <h4>${escapeHtml(user.fullName)}</h4>
                    <span>${escapeHtml(user.company)} - ${escapeHtml(user.position)}</span>
                </div>
                <p>${escapeHtml(user.email)}</p>
                <div class="item-actions">
                    <button class="approve-btn" onclick="approveAlumniUser(${user.id})">Approve</button>
                    <button class="reject-btn" onclick="rejectAlumniUser(${user.id})">Reject</button>
                </div>
            `;
            list.appendChild(item);
        });
    } catch (error) {
        console.error('Error loading pending alumni:', error);
    }
}

async function approveAlumniUser(userId) {
    try {
        const response = await approveAlumni(userId);
        if (response.success) {
            alert('Alumni approved successfully!');
            loadPendingAlumni();
        }
    } catch (error) {
        console.error('Error approving alumni:', error);
    }
}

async function rejectAlumniUser(userId) {
    try {
        const response = await rejectAlumni(userId);
        if (response.success) {
            alert('Alumni rejected!');
            loadPendingAlumni();
        }
    } catch (error) {
        console.error('Error rejecting alumni:', error);
    }
}

async function loadReportedContent() {
    const sections = document.querySelectorAll('.admin-section');
    sections.forEach(s => s.style.display = 'none');
    document.getElementById('reportedContentSection').style.display = 'block';

    try {
        const reported = await getReportedContent();
        const list = document.getElementById('reportedList');
        
        list.innerHTML = '';
        
        if (!reported.data || reported.data.length === 0) {
            list.innerHTML = '<p>No reported content</p>';
            return;
        }

        reported.data.forEach(item => {
            const reportItem = document.createElement('div');
            reportItem.className = 'report-item';
            reportItem.innerHTML = `
                <div class="report-item-header">
                    <h4>${escapeHtml(item.type)}: ${escapeHtml(item.title)}</h4>
                    <span>${item.reportCount} reports</span>
                </div>
                <p style="color: #666;">Reason: ${escapeHtml(item.reason)}</p>
                <div class="item-actions">
                    <button class="delete-btn" onclick="deleteContent(${item.id})">Delete Content</button>
                </div>
            `;
            list.appendChild(reportItem);
        });
    } catch (error) {
        console.error('Error loading reported content:', error);
    }
}

async function deleteContent(contentId) {
    if (confirm('Are you sure you want to delete this content?')) {
        try {
            const response = await deleteContent(contentId);
            if (response.success) {
                alert('Content deleted!');
                loadReportedContent();
            }
        } catch (error) {
            console.error('Error deleting content:', error);
        }
    }
}

// Utility function to escape HTML
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Additional Utility Functions
function deleteQuestionConfirm(questionId) {
    if (confirm('Are you sure you want to delete this question?')) {
        deleteQuestion(questionId).then(() => {
            alert('Question deleted!');
            loadMyQuestions();
        }).catch(error => {
            console.error('Error:', error);
            alert('Error deleting question');
        });
    }
}

function deleteAnswerConfirm(answerId) {
    if (confirm('Are you sure you want to delete this answer?')) {
        deleteAnswer(answerId).then(() => {
            alert('Answer deleted!');
            // Reload the question
        }).catch(error => {
            console.error('Error:', error);
            alert('Error deleting answer');
        });
    }
}

function requestMentorshipModal(alumniId, alumniName) {
    const message = prompt(`Request mentorship from ${alumniName}:\n\n(Optional message)`);
    if (message !== null) {
        requestMentorship(alumniId, message).then(response => {
            if (response.success) {
                alert('Mentorship request sent!');
            }
        }).catch(error => {
            console.error('Error:', error);
            alert('Error sending mentorship request');
        });
    }
}

function search() {
    const query = document.getElementById('searchInput').value;
    if (query.trim()) {
        // TODO: Implement search functionality
        console.log('Searching for:', query);
    }
}

// Modal closing on outside click
window.onclick = function(event) {
    const modal = document.getElementById('questionDetailModal');
    if (modal && event.target == modal) {
        modal.style.display = 'none';
    }
    
    const askModal = document.getElementById('askModal');
    if (askModal && event.target == askModal) {
        askModal.style.display = 'none';
    }
}

// Initialize on dashboard page
if (document.getElementById('feedContent')) {
    checkAuth();
    loadFeed();
}
