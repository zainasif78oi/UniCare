// ===== UniCare Authentication & API Management =====

// API Base URL
const API_BASE = 'tables';

// Simple client-side password hashing (for demonstration)
function hashPassword(password) {
    // Simple hash using btoa (Base64) - in production, use proper hashing
    return btoa(password + 'unicare_salt_2024');
}

// Check if user is logged in
function isLoggedIn() {
    return localStorage.getItem('unicare_user') !== null;
}

// Get current user
function getCurrentUser() {
    const userStr = localStorage.getItem('unicare_user');
    return userStr ? JSON.parse(userStr) : null;
}

// Set current user
function setCurrentUser(user) {
    localStorage.setItem('unicare_user', JSON.stringify(user));
}

// Logout
function logout() {
    localStorage.removeItem('unicare_user');
    window.location.href = 'index.html';
}

// Show flash message
function showFlash(message, type = 'info') {
    const flashContainer = document.getElementById('flash-messages');
    if (!flashContainer) return;

    const flash = document.createElement('div');
    flash.className = `flash ${type}`;
    flash.innerHTML = `
        <span>${message}</span>
    `;
    
    flashContainer.appendChild(flash);
    
    setTimeout(() => {
        flash.style.animation = 'fadeOut 0.5s ease-out';
        setTimeout(() => flash.remove(), 500);
    }, 5000);
}

// Validate email format
function validateEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Validate password strength
function validatePassword(password) {
    return password.length >= 6;
}

// API Functions

// Get all users
async function getAllUsers() {
    try {
        const response = await fetch(`${API_BASE}/users?limit=1000`);
        const data = await response.json();
        return data.data || [];
    } catch (error) {
        console.error('Error fetching users:', error);
        return [];
    }
}

// Get user by ID
async function getUserById(userId) {
    try {
        const response = await fetch(`${API_BASE}/users/${userId}`);
        if (!response.ok) return null;
        return await response.json();
    } catch (error) {
        console.error('Error fetching user:', error);
        return null;
    }
}

// Find user by roll/emp ID
async function findUserByRollEmpId(rollEmpId) {
    try {
        const users = await getAllUsers();
        return users.find(user => user.id === rollEmpId);
    } catch (error) {
        console.error('Error finding user:', error);
        return null;
    }
}

// Create user
async function createUser(userData) {
    try {
        const response = await fetch(`${API_BASE}/users`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(userData)
        });
        
        if (!response.ok) {
            throw new Error('Failed to create user');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error creating user:', error);
        throw error;
    }
}

// Update user
async function updateUser(recordId, userData) {
    try {
        const response = await fetch(`${API_BASE}/users/${recordId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(userData)
        });
        
        if (!response.ok) {
            throw new Error('Failed to update user');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error updating user:', error);
        throw error;
    }
}

// Get all complaints
async function getAllComplaints() {
    try {
        const response = await fetch(`${API_BASE}/complaints?limit=1000&sort=-date_created`);
        const data = await response.json();
        return data.data || [];
    } catch (error) {
        console.error('Error fetching complaints:', error);
        return [];
    }
}

// Get complaints by user ID
async function getComplaintsByUserId(userId) {
    try {
        const complaints = await getAllComplaints();
        return complaints.filter(complaint => complaint.user_id === userId);
    } catch (error) {
        console.error('Error fetching user complaints:', error);
        return [];
    }
}

// Get complaint by ID
async function getComplaintById(complaintId) {
    try {
        const response = await fetch(`${API_BASE}/complaints/${complaintId}`);
        if (!response.ok) return null;
        return await response.json();
    } catch (error) {
        console.error('Error fetching complaint:', error);
        return null;
    }
}

// Create complaint
async function createComplaint(complaintData) {
    try {
        const response = await fetch(`${API_BASE}/complaints`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(complaintData)
        });
        
        if (!response.ok) {
            throw new Error('Failed to create complaint');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error creating complaint:', error);
        throw error;
    }
}

// Update complaint
async function updateComplaint(recordId, complaintData) {
    try {
        const response = await fetch(`${API_BASE}/complaints/${recordId}`, {
            method: 'PATCH',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(complaintData)
        });
        
        if (!response.ok) {
            throw new Error('Failed to update complaint');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error updating complaint:', error);
        throw error;
    }
}

// Delete complaint
async function deleteComplaint(recordId) {
    try {
        const response = await fetch(`${API_BASE}/complaints/${recordId}`, {
            method: 'DELETE'
        });
        
        if (!response.ok) {
            throw new Error('Failed to delete complaint');
        }
        
        return true;
    } catch (error) {
        console.error('Error deleting complaint:', error);
        throw error;
    }
}

// Generate unique complaint ID
function generateComplaintId() {
    const timestamp = Date.now();
    const random = Math.floor(Math.random() * 1000);
    return `UC${timestamp}${random}`;
}

// Format date
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Protect page (redirect if not logged in)
function protectPage(requiredRole = null) {
    const user = getCurrentUser();
    
    if (!user) {
        window.location.href = 'login.html';
        return false;
    }
    
    if (requiredRole && user.role !== requiredRole) {
        showFlash('Access denied. Insufficient permissions.', 'error');
        setTimeout(() => {
            window.location.href = 'index.html';
        }, 2000);
        return false;
    }
    
    return true;
}

// Initialize page (add user info to header if logged in)
function initializePage() {
    const user = getCurrentUser();
    
    if (user) {
        const navUser = document.getElementById('nav-user');
        if (navUser) {
            navUser.innerHTML = `
                <span>Welcome, ${user.name}</span>
                <a href="#" onclick="logout()" class="btn btn-danger">Logout</a>
            `;
        }
    }
}

// Add CSS for fadeOut animation
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeOut {
        from { opacity: 1; }
        to { opacity: 0; }
    }
`;
document.head.appendChild(style);

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializePage);
