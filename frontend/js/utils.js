/**
 * FreeLearn LMS - JavaScript Utilities
 */

// ==========================================
// Toast Notification System
// ==========================================

/**
 * Show a toast notification
 * @param {string} message - The message to display
 * @param {string} type - Type: 'success' | 'error' | 'warning' | 'info'
 * @param {number} duration - Duration in ms (default 5000)
 */
function showToast(message, type = 'info', duration = 5000) {
  // Create container if it doesn't exist
  let container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    container.setAttribute('aria-live', 'polite');
    container.setAttribute('aria-atomic', 'true');
    document.body.appendChild(container);
  }

  // Create toast element
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.setAttribute('role', 'alert');

  // Icon mapping
  const icons = {
    success: '\u2713',
    error: '\u2717',
    warning: '\u26A0',
    info: '\u2139'
  };

  toast.innerHTML = `
    <span class="toast-icon" aria-hidden="true">${icons[type] || icons.info}</span>
    <div class="toast-content">
      <div class="toast-message">${escapeHtml(message)}</div>
    </div>
    <button class="toast-close" aria-label="Close notification" onclick="this.parentElement.remove()">\u00D7</button>
  `;

  container.appendChild(toast);

  // Auto-remove after duration
  setTimeout(() => {
    if (toast.parentElement) {
      toast.style.animation = 'toastSlideOut 0.3s ease-out forwards';
      setTimeout(() => toast.remove(), 300);
    }
  }, duration);

  return toast;
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

// ==========================================
// LocalStorage Helpers
// ==========================================

const Storage = {
  get(key, defaultValue = null) {
    try {
      const item = localStorage.getItem(key);
      return item ? JSON.parse(item) : defaultValue;
    } catch {
      return defaultValue;
    }
  },

  set(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
      return true;
    } catch {
      return false;
    }
  },

  remove(key) {
    localStorage.removeItem(key);
  },

  clear() {
    localStorage.clear();
  }
};

// ==========================================
// Dark Mode Utilities
// ==========================================

/**
 * Toggle dark mode and update aria-pressed on toggle buttons
 */
function toggleDarkMode() {
  const body = document.body;

  // Add transition class only during toggle (prevents flash on page load)
  body.classList.add('dark-mode-transitioning');
  setTimeout(() => body.classList.remove('dark-mode-transitioning'), 300);

  const isDark = body.classList.toggle('dark-mode');

  // Update all dark mode toggles (fixed button style)
  document.querySelectorAll('.dark-mode-toggle').forEach(btn => {
    const icon = btn.querySelector('#modeIcon') || btn.querySelector('[id="modeIcon"]');
    const text = btn.querySelector('#modeText') || btn.querySelector('[id="modeText"]');
    btn.setAttribute('aria-pressed', isDark);
    if (icon) icon.textContent = isDark ? '\u2600' : '\u263D';
    if (text) text.textContent = isDark ? 'Light Mode' : 'Dark Mode';
  });

  // Update nav-style toggle (landing page)
  document.querySelectorAll('.nav-dm-toggle').forEach(btn => {
    const icon = btn.querySelector('#modeIcon') || btn.querySelector('span:first-child');
    const text = btn.querySelector('#modeText') || btn.querySelector('span:last-child');
    btn.setAttribute('aria-pressed', isDark);
    if (icon) icon.textContent = isDark ? '\u2600' : '\u263D';
    if (text && text !== icon) text.textContent = isDark ? 'Light' : 'Dark';
  });

  // Save preference
  Storage.set('darkMode', isDark ? 'enabled' : 'disabled');
}

/**
 * Initialize dark mode from saved preference
 */
function initDarkMode() {
  const darkMode = Storage.get('darkMode');
  const isDark = darkMode === 'enabled';

  if (isDark) {
    document.body.classList.add('dark-mode');
  }

  // Set initial state on fixed toggle buttons
  document.querySelectorAll('.dark-mode-toggle').forEach(btn => {
    btn.setAttribute('aria-pressed', isDark);
    const icon = btn.querySelector('#modeIcon');
    const text = btn.querySelector('#modeText');
    if (icon) icon.textContent = isDark ? '\u2600' : '\u263D';
    if (text) text.textContent = isDark ? 'Light Mode' : 'Dark Mode';
  });

  // Set initial state on nav-style toggle
  document.querySelectorAll('.nav-dm-toggle').forEach(btn => {
    btn.setAttribute('aria-pressed', isDark);
    const icon = btn.querySelector('#modeIcon') || btn.querySelector('span:first-child');
    const text = btn.querySelector('#modeText') || btn.querySelector('span:last-child');
    if (icon) icon.textContent = isDark ? '\u2600' : '\u263D';
    if (text && text !== icon) text.textContent = isDark ? 'Light' : 'Dark';
  });
}

// ==========================================
// Focus Trap for Modals
// ==========================================

/**
 * Create a focus trap within a modal element
 * @param {HTMLElement} modalElement - The modal to trap focus within
 */
function trapFocus(modalElement) {
  const focusableElements = modalElement.querySelectorAll(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  );

  if (focusableElements.length === 0) return;

  const firstElement = focusableElements[0];
  const lastElement = focusableElements[focusableElements.length - 1];

  function handleTabKey(e) {
    if (e.key !== 'Tab') return;

    if (e.shiftKey) {
      if (document.activeElement === firstElement) {
        e.preventDefault();
        lastElement.focus();
      }
    } else {
      if (document.activeElement === lastElement) {
        e.preventDefault();
        firstElement.focus();
      }
    }
  }

  modalElement.addEventListener('keydown', handleTabKey);

  // Store cleanup function
  modalElement._focusTrapCleanup = () => {
    modalElement.removeEventListener('keydown', handleTabKey);
  };

  // Focus first element
  firstElement.focus();
}

/**
 * Release focus trap from a modal
 * @param {HTMLElement} modalElement - The modal to release
 */
function releaseFocusTrap(modalElement) {
  if (modalElement._focusTrapCleanup) {
    modalElement._focusTrapCleanup();
    delete modalElement._focusTrapCleanup;
  }
}

// ==========================================
// Modal Utilities
// ==========================================

/**
 * Open a modal with proper accessibility
 * @param {string} modalId - ID of the modal element
 */
function openModal(modalId) {
  const modal = document.getElementById(modalId);
  if (!modal) return;

  modal.classList.add('active');
  modal.setAttribute('aria-modal', 'true');

  // Find or create title
  let titleEl = modal.querySelector('[id*="title"], h2, h3');
  if (titleEl && !modal.id.includes('title')) {
    modal.setAttribute('aria-labelledby', titleEl.id || undefined);
  }

  // Trap focus
  trapFocus(modal);

  // Prevent body scroll
  document.body.style.overflow = 'hidden';
}

/**
 * Close a modal with proper accessibility
 * @param {string} modalId - ID of the modal element
 */
function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  if (!modal) return;

  modal.classList.remove('active');
  modal.removeAttribute('aria-modal');
  modal.removeAttribute('aria-labelledby');

  // Release focus trap
  releaseFocusTrap(modal);

  // Restore body scroll
  document.body.style.overflow = '';
}

// ==========================================
// Initialize on DOM Ready
// ==========================================

document.addEventListener('DOMContentLoaded', () => {
  // Initialize dark mode if toggle exists
  if (document.querySelector('.dark-mode-toggle')) {
    initDarkMode();
  }

  // Close modals on overlay click
  document.querySelectorAll('.modal-overlay, [class*="modal"]').forEach(overlay => {
    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) {
        overlay.classList.remove('active');
        releaseFocusTrap(overlay);
        document.body.style.overflow = '';
      }
    });
  });

  // Close modals on Escape key
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      document.querySelectorAll('.modal-overlay.active, [class*="modal"].active').forEach(modal => {
        modal.classList.remove('active');
        releaseFocusTrap(modal);
        document.body.style.overflow = '';
      });
    }
  });
});
