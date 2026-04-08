# Requirements Document

## Introduction

This document specifies improvements to the FreeLearn LMS — a web-based learning management system built with Flask (Python), Turso DB (libSQL), and Vanilla JS. The improvements cover five areas: replacing localStorage-based session management with JWT authentication, adding a one-click "Studied Today" quick action, showing a streak alert on the dashboard, exposing a public learner profile page, and adding search/filter to the My Courses tab.

Both the SQLite variant (`app.py`) and the Turso variant (`app_turso.py`) are in scope for all backend changes.

## Glossary

- **Auth_Service**: The Flask authentication blueprint (`sqlite_auth_routes.py` / `turso_auth_routes.py`) responsible for login, signup, and token operations.
- **JWT**: JSON Web Token — a signed, stateless token encoding user identity and claims.
- **API_Client**: The frontend JavaScript code that communicates with the Flask backend via `fetch`.
- **Dashboard**: The `dashboard.html` page and its associated JavaScript, representing the authenticated user's home screen.
- **Activity_Service**: The Flask activity blueprint (`sqlite_activity_routes.py` / `turso_activity_routes.py`) responsible for logging and retrieving learning activity.
- **Streak_Service**: The Flask streak blueprint (`sqlite_streak_routes.py` / `turso_streak_routes.py`) responsible for computing and updating learning streaks.
- **Course_Service**: The Flask course blueprint responsible for course CRUD and progress tracking.
- **Profile_Page**: The public-facing page at `/profile/<user_id>` that displays a learner's public stats.
- **Toast**: A transient, non-blocking UI notification that appears briefly and then disappears.
- **study_session**: An `action_type` value in the `activity_log` table representing a manual or automatic study event.
- **In-Progress Course**: A course record where progress is greater than 0% and less than 100%.
- **Streak**: The count of consecutive calendar days on which a user has logged at least one activity entry.

---

## Requirements

### Requirement 1: JWT Authentication

**User Story:** As a registered user, I want my session to be secured with a JWT token, so that my identity is verified on every API request without relying on an unprotected localStorage value.

#### Acceptance Criteria

1. WHEN a user submits valid login credentials, THE Auth_Service SHALL return a signed JWT token containing the user's `id`, `name`, and `role` with a configurable expiry (default 7 days).
2. WHEN a user submits invalid login credentials, THE Auth_Service SHALL return an HTTP 401 response and SHALL NOT issue a token.
3. WHEN login succeeds, THE API_Client SHALL store the JWT token in `localStorage` under the key `token` and SHALL remove any previously stored `user_id` key.
4. WHEN making any request to a protected API endpoint, THE API_Client SHALL include the token in the `Authorization` header using the `Bearer` scheme.
5. WHEN a protected endpoint receives a request, THE Auth_Service SHALL verify the JWT signature and expiry before processing the request.
6. IF a protected endpoint receives a request with a missing, malformed, or expired token, THEN THE Auth_Service SHALL return an HTTP 401 response with a descriptive error message.
7. WHEN a user logs out, THE API_Client SHALL remove the `token` key from `localStorage` and redirect the user to the login page.
8. THE Auth_Service SHALL apply JWT verification to all protected routes in both the SQLite variant (`app.py`) and the Turso variant (`app_turso.py`).
9. WHEN a JWT token is issued, THE Auth_Service SHALL sign it using a secret key read from an environment variable named `JWT_SECRET_KEY`.
10. IF the `JWT_SECRET_KEY` environment variable is not set, THEN THE Auth_Service SHALL refuse to start and SHALL log a descriptive error message.

---

### Requirement 2: "Studied Today" Quick Action

**User Story:** As a learner, I want a one-click button on my dashboard to mark that I studied today, so that I can maintain my streak without manually updating course progress.

#### Acceptance Criteria

1. THE Dashboard SHALL display a "Studied Today" button on the home tab when the user is authenticated.
2. WHEN the user clicks the "Studied Today" button, THE API_Client SHALL send a POST request to the activity log endpoint with `action_type` set to `study_session` and `course_id` and `course_title` set to the user's most recent in-progress course.
3. WHEN the activity entry is created, THE Activity_Service SHALL trigger a streak update for the user via the Streak_Service.
4. WHEN the activity is successfully logged, THE Dashboard SHALL display a Toast notification confirming the action (e.g., "Study session logged for [course title]").
5. IF the user has no in-progress courses, THEN THE Dashboard SHALL display a Toast notification informing the user that no in-progress course was found and SHALL NOT send a log request.
6. WHEN the "Studied Today" button is clicked, THE Dashboard SHALL NOT modify the numeric progress value of any course.
7. WHEN the activity is successfully logged, THE Dashboard SHALL refresh the streak display on the home tab to reflect the updated streak value.

---

### Requirement 3: Streak Alert on Dashboard

**User Story:** As a learner with an active streak, I want to see a contextual alert when I haven't studied today, so that I am reminded to keep my streak alive.

#### Acceptance Criteria

1. WHEN the Dashboard home tab loads and the user's `current_streak` is greater than 0 AND the user's `last_activity_date` is not today's date, THE Dashboard SHALL display an alert with the message: "Your streak will break today! Study something to keep it going 🔥".
2. WHEN the Dashboard home tab loads and the user's `current_streak` is 0, THE Dashboard SHALL display a motivational message: "Start your streak today!".
3. WHEN the Dashboard home tab loads and the user has already logged activity today, THE Dashboard SHALL NOT display either streak alert.
4. WHEN the user logs activity (via the "Studied Today" button or any other activity-logging action), THE Dashboard SHALL dismiss the streak alert without requiring a page reload.
5. THE Dashboard SHALL retrieve streak status from the Streak_Service using the authenticated user's identity from the JWT token.

---

### Requirement 4: Public Learner Profile Page

**User Story:** As a learner, I want a shareable public profile page, so that I can show my learning progress and certificates to others.

#### Acceptance Criteria

1. THE Profile_Page SHALL be accessible at the URL `/profile/<user_id>` without requiring authentication.
2. WHEN a valid `user_id` is requested, THE Profile_Page SHALL display the learner's name, current streak, longest streak, and total learning hours.
3. WHEN a valid `user_id` is requested, THE Profile_Page SHALL display a list of completed courses, each showing the course title and platform name.
4. WHEN a valid `user_id` is requested, THE Profile_Page SHALL display a list of certificates earned, each showing the certificate name and domain (no file download link).
5. THE Profile_Page SHALL include a "Start your own learning journey" call-to-action that links to the signup page.
6. IF the requested `user_id` does not exist, THEN THE Profile_Page SHALL display a "Profile not found" message and SHALL NOT expose any other user data.
7. THE Course_Service SHALL expose a public endpoint `GET /courses/public/<user_id>` that returns only completed courses (title and platform) for the given user, requiring no authentication.
8. THE Streak_Service SHALL expose a public endpoint `GET /streaks/public/<user_id>` that returns `current_streak`, `longest_streak`, and `total_hours` for the given user, requiring no authentication.
9. THE Certificate_Service SHALL expose a public endpoint `GET /certificates/public/<user_id>` that returns certificate names and domains only (no base64 file data) for the given user, requiring no authentication.
10. WHILE displaying a public profile, THE Profile_Page SHALL NOT expose the user's email address or any other private account information.

---

### Requirement 5: Course Search and Filter on My Courses Tab

**User Story:** As a learner with many courses, I want to search and filter my courses on the My Courses tab, so that I can quickly find the course I want to work on.

#### Acceptance Criteria

1. THE Dashboard SHALL display a search bar on the My Courses tab that accepts free-text input.
2. WHEN the user types in the search bar, THE Dashboard SHALL filter the displayed course list in real time to show only courses whose title contains the search string (case-insensitive), without a page reload.
3. THE Dashboard SHALL display filter buttons on the My Courses tab with the options: All, In Progress, Completed, and Not Started.
4. WHEN the user clicks a filter button, THE Dashboard SHALL update the displayed course list to show only courses matching the selected status, without a page reload.
5. WHEN both a search string and a status filter are active, THE Dashboard SHALL apply both filters simultaneously, showing only courses that match both criteria.
6. WHEN the search bar is cleared, THE Dashboard SHALL restore the full course list subject to any active status filter.
7. WHEN a filter button is selected, THE Dashboard SHALL visually indicate the active filter to distinguish it from inactive filter buttons.
8. THE Dashboard SHALL perform all search and filter operations on the already-loaded course data in memory and SHALL NOT make additional API requests per keystroke or filter click.
