// ============================================================
//  API Configuration - FreeLearn LMS
// ============================================================

const API_BASE_URL = (window.location.hostname === '127.0.0.1' || window.location.hostname === 'localhost')
    ? 'http://127.0.0.1:5000'   // Local development - always hit Flask directly
    : window.location.origin;    // ngrok / production - same origin
