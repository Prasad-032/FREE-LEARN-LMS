// ============================================================
//  API Configuration - FreeLearn LMS
// ============================================================

const API_BASE_URL = (window.location.hostname === '127.0.0.1' || window.location.hostname === 'localhost')
    ? 'http://127.0.0.1:5000'
    : window.location.origin;

// ── Auth helpers ──────────────────────────────────────────────

function getAuthHeaders() {
    const token = localStorage.getItem('token');
    return token ? { 'Authorization': `Bearer ${token}` } : {};
}

function getUserIdFromToken() {
    // Always prefer the explicitly stored user_id (set during login)
    const uid = localStorage.getItem('user_id');
    if (uid && uid !== 'undefined' && uid !== 'null') return uid;
    // Fallback: decode token payload (works for both Firebase and custom JWT)
    const token = localStorage.getItem('token');
    if (!token) return null;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        // Firebase uses 'user_id' (in the token) or 'sub'
        return String(payload.user_id || payload.sub || '');
    } catch (e) { return null; }
}

function getUserNameFromToken() {
    const name = localStorage.getItem('user_name');
    if (name && name !== 'undefined' && name !== 'null') return name;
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
        if (!payload.exp) return true; // no expiry = valid
        return payload.exp * 1000 > Date.now();
    } catch (e) { return false; }
}

// ── Firebase token auto-refresh ──────────────────────────────
// Firebase tokens expire after 1 hour — refresh silently in background
async function refreshFirebaseToken() {
    try {
        // Only works if firebase-config.js is loaded (login/dashboard pages)
        if (typeof firebase !== 'undefined' && firebase.auth) {
            const user = firebase.auth().currentUser;
            if (user) {
                const newToken = await user.getIdToken(true); // force refresh
                localStorage.setItem('token', newToken);
                return newToken;
            }
        }
    } catch (e) { /* silent fail */ }
    return null;
}

// Auto-refresh token every 50 minutes (before 1hr expiry)
(function() {
    const token = localStorage.getItem('token');
    if (!token) return;
    try {
        const payload = JSON.parse(atob(token.split('.')[1]));
        // Only set up refresh for Firebase tokens (RS256, has 'firebase' claim)
        if (payload.firebase) {
            setInterval(refreshFirebaseToken, 50 * 60 * 1000);
        }
    } catch(e) {}
})();
