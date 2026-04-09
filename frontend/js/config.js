// ============================================================
//  API Configuration - FreeLearn LMS
// ============================================================

const API_BASE_URL = (window.location.hostname === '127.0.0.1' || window.location.hostname === 'localhost')
    ? 'http://127.0.0.1:5000'   // Local development - always hit Flask directly
    : window.location.origin;    // ngrok / production - same origin

// ── JWT / Firebase Auth helpers ──────────────────────────────
function getAuthHeaders() {
    const token = localStorage.getItem('token');
    return token ? { 'Authorization': `Bearer ${token}` } : {};
}

function getUserIdFromToken() {
    // Firebase UID stored directly
    const uid = localStorage.getItem('user_id');
    if (uid) return uid;
    // Fallback: decode JWT payload
    const token = localStorage.getItem('token');
    if (!token) return null;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        return String(payload.user_id || payload.sub || '');
    } catch (e) { return null; }
}

function getUserNameFromToken() {
    const name = localStorage.getItem('user_name');
    if (name) return name;
    const token = localStorage.getItem('token');
    if (!token) return null;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        return payload.name || null;
    } catch (e) { return null; }
}

function isTokenValid() {
    const token = localStorage.getItem('token');
    if (!token) return false;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        // Firebase tokens use 'exp' same as JWT
        return payload.exp * 1000 > Date.now();
    } catch (e) { return false; }
}
