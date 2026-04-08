// ============================================================
//  API Configuration - FreeLearn LMS
// ============================================================

const API_BASE_URL = (window.location.hostname === '127.0.0.1' || window.location.hostname === 'localhost')
    ? 'http://127.0.0.1:5000'   // Local development - always hit Flask directly
    : window.location.origin;    // ngrok / production - same origin

// ── JWT Auth helpers ──────────────────────────────────────
function getAuthHeaders() {
    const token = localStorage.getItem('token');
    return token ? { 'Authorization': `Bearer ${token}` } : {};
}

function getUserIdFromToken() {
    const token = localStorage.getItem('token');
    if (!token) return null;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        return String(payload.user_id);
    } catch (e) {
        return null;
    }
}

function getUserNameFromToken() {
    const token = localStorage.getItem('token');
    if (!token) return null;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        return payload.name || null;
    } catch (e) {
        return null;
    }
}

function isTokenValid() {
    const token = localStorage.getItem('token');
    if (!token) return false;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        return payload.exp * 1000 > Date.now();
    } catch (e) {
        return false;
    }
}
