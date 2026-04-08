# Implementation Plan: FreeLearn LMS Improvements

## Overview

Incremental implementation across five phases. Each phase builds on the previous. JWT authentication is the foundation — all other phases depend on it being in place first.

## Tasks

- [x] 1. Phase 1: JWT Authentication

  - [x] 1.1 Add PyJWT dependency and create `backend/jwt_utils.py`
    - Add `PyJWT` to `requirements.txt`
    - Create `backend/jwt_utils.py` with `generate_token`, `verify_token`, and `jwt_required` decorator as specified in the design
    - `jwt_required` reads the `Bearer` token from the `Authorization` header and injects `g.user_id` and `g.user_role`
    - _Requirements: 1.1, 1.4, 1.5, 1.6, 1.9_

  - [ ]* 1.2 Write property test for JWT token payload completeness
    - **Property 1: JWT token payload completeness**
    - **Validates: Requirements 1.1, 1.9**
    - Use Hypothesis; vary random user dicts (id, name, role); assert round-trip decode returns original fields and `exp` ≈ 7 days from now

  - [ ]* 1.3 Write property test for token verification rejecting invalid tokens
    - **Property 4: Token verification rejects invalid tokens**
    - **Validates: Requirements 1.5, 1.6**
    - Use Hypothesis; vary expired tokens, tampered signatures, and random garbage strings; assert `verify_token` raises and `jwt_required` returns HTTP 401 with non-empty `message`

  - [x] 1.4 Add `JWT_SECRET_KEY` startup guard to `app.py` and `app_turso.py`
    - Add `if not os.environ.get("JWT_SECRET_KEY"): raise RuntimeError(...)` at startup in both files
    - _Requirements: 1.10_

  - [x] 1.5 Update login routes to return a JWT token
    - In `sqlite_auth_routes.py` and `turso_auth_routes.py`, import `generate_token` from `jwt_utils` and replace the login response to return `{"token": token}` instead of `user_id`
    - _Requirements: 1.1, 1.2_

  - [ ]* 1.6 Write property test for invalid credentials producing no token
    - **Property 2: Invalid credentials produce no token**
    - **Validates: Requirements 1.2**
    - Use Hypothesis; vary email/password pairs not matching DB; assert HTTP 401 and no `token` field in response body

  - [x] 1.7 Apply `jwt_required` decorator to all protected routes (SQLite variant)
    - Decorate all routes in `sqlite_course_routes.py`, `sqlite_certificate_routes.py`, `sqlite_activity_routes.py`, `sqlite_streak_routes.py` as listed in the design
    - Replace any `request.json.get('user_id')` reads with `g.user_id` where applicable
    - _Requirements: 1.5, 1.6, 1.8_

  - [x] 1.8 Apply `jwt_required` decorator to all protected routes (Turso variant)
    - Same as 1.7 but for `turso_course_routes.py`, `turso_certificate_routes.py`, `turso_activity_routes.py`, `turso_streak_routes.py`
    - _Requirements: 1.5, 1.6, 1.8_

  - [x] 1.9 Update `frontend/js/config.js` with `getAuthHeaders()`
    - Add the `getAuthHeaders()` helper function that reads `token` from `localStorage` and returns the `Authorization: Bearer <token>` header object
    - _Requirements: 1.4_

  - [ ]* 1.10 Write property test for auth header format
    - **Property 3: Auth header format**
    - **Validates: Requirements 1.4**
    - Use fast-check; vary random non-empty token strings; assert `getAuthHeaders()` returns `{ Authorization: "Bearer <token>" }`

  - [x] 1.11 Update frontend pages to use JWT token
    - In `frontend/index.html` (login page): on login success, call `localStorage.removeItem('user_id')` and `localStorage.setItem('token', data.token)`; decode `user_id` from token payload using `getUserIdFromToken()`
    - In `frontend/signup.html`: same token storage pattern on signup success
    - In `frontend/dashboard.html`: replace all `localStorage.getItem('user_id')` with `getUserIdFromToken()`; add `...getAuthHeaders()` to all protected `fetch` calls
    - In `frontend/course-viewer.html`: add `...getAuthHeaders()` to all protected `fetch` calls
    - On logout: `localStorage.removeItem('token')` and redirect to login
    - _Requirements: 1.3, 1.4, 1.7_

  - [ ]* 1.12 Write integration smoke test for JWT decorator coverage
    - Call every protected route without a token; assert all return HTTP 401
    - Call `/auth/login` and `/auth/signup` without a token; assert they do NOT return 401
    - _Requirements: 1.5, 1.6, 1.8_

- [ ] 2. Checkpoint — Phase 1 complete
  - Ensure all tests pass. Verify login → token → protected API call works end-to-end. Ask the user if questions arise.

- [ ] 3. Phase 2: Quick Actions & Streak Alert

  - [x] 3.1 Add "Studied Today" button HTML to `dashboard.html`
    - Add `<button id="studiedTodayBtn">📚 Studied Today</button>` to the home tab below the stats cards
    - Add streak alert and motivation HTML elements: `<div id="streakAlert">` and `<div id="streakMotivation">` (both `display:none` initially)
    - _Requirements: 2.1, 3.1, 3.2_

  - [x] 3.2 Implement `logStudiedToday()` JS function in `dashboard.html`
    - Find the last in-progress course from `allCourses`; if none, show toast and return
    - POST to `/activity/log` with `action_type: 'study_session'`, the course's `id` and `title`, and `duration_seconds: 0`
    - On success: show toast with course title, call `loadActivityFeed()` and `updateStats()`
    - Disable/re-enable button during request
    - Wire button click to `logStudiedToday()`
    - _Requirements: 2.2, 2.3, 2.4, 2.5, 2.6, 2.7_

  - [ ]* 3.3 Write property test for most-recent in-progress course selection
    - **Property 5: Most-recent in-progress course selection**
    - **Validates: Requirements 2.2**
    - Use fast-check; vary random course arrays with at least one `In Progress` course; assert the selected course is the last in-progress entry by index

  - [ ]* 3.4 Write property test for study session not mutating course progress
    - **Property 6: Study session does not mutate course progress**
    - **Validates: Requirements 2.6**
    - Use fast-check; vary random course arrays; assert all `completed_lessons` and `status` values are unchanged after `logStudiedToday()` completes

  - [x] 3.5 Implement `updateStreakAlert()` JS function in `dashboard.html`
    - Compare `streakData.last_activity_date` to today's ISO date string
    - Show `#streakAlert` if `current_streak > 0` and not studied today; show `#streakMotivation` if `current_streak === 0`; hide both otherwise
    - Call `updateStreakAlert()` from `updateStats()` after streak data is fetched
    - Also call it after a successful `logStudiedToday()` to dismiss the alert without reload
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

  - [ ]* 3.6 Write property test for streak alert visibility invariant
    - **Property 7: Streak alert visibility invariant**
    - **Validates: Requirements 3.1, 3.3**
    - Use fast-check; vary random streak data objects; assert alert is visible iff `current_streak > 0` AND `last_activity_date !== today`

- [ ] 4. Checkpoint — Phase 2 complete
  - Ensure all tests pass. Verify "Studied Today" button logs activity and streak alert shows/hides correctly. Ask the user if questions arise.

- [x] 5. Phase 3: Public Profile Page

  - [x] 5.1 Add public API endpoint `GET /courses/public/<user_id>` (SQLite and Turso)
    - In `sqlite_course_routes.py` and `turso_course_routes.py`, add a route with no `jwt_required` decorator
    - Query courses where `user_id = <user_id>` and `status = 'Completed'`; return only `[{title, platform}]`
    - If user not found, return `[]`
    - _Requirements: 4.3, 4.7_

  - [x] 5.2 Add public API endpoint `GET /streaks/public/<user_id>` (SQLite and Turso)
    - In `sqlite_streak_routes.py` and `turso_streak_routes.py`, add a route with no `jwt_required` decorator
    - Return `{name, current_streak, longest_streak, total_hours}` — query `users` table for `name`
    - If user not found, return zeros and empty name
    - _Requirements: 4.2, 4.8_

  - [x] 5.3 Add public API endpoint `GET /certificates/public/<user_id>` (SQLite and Turso)
    - In `sqlite_certificate_routes.py` and `turso_certificate_routes.py`, add a route with no `jwt_required` decorator
    - Return only `[{name, domain}]` — explicitly exclude `file_data` and `file_path`
    - _Requirements: 4.4, 4.9, 4.10_

  - [ ]* 5.4 Write property test for public endpoints excluding private fields
    - **Property 8: Public endpoints exclude private fields**
    - **Validates: Requirements 4.4, 4.9, 4.10**
    - Use Hypothesis; vary user_ids with seeded DB data; assert `email`, `password`, `file_data` are absent from all response objects

  - [ ]* 5.5 Write property test for public courses returning only completed courses
    - **Property 9: Public courses endpoint returns only completed courses**
    - **Validates: Requirements 4.3, 4.7**
    - Use Hypothesis; vary user_ids with mixed-status courses; assert every returned course has `status === 'Completed'` and only `title` and `platform` fields are present

  - [x] 5.6 Add Flask route `/profile/<user_id>` to `app.py` and `app_turso.py`
    - Add `@app.route("/profile/<user_id>")` that redirects to `/profile.html?id=<user_id>`
    - No auth required
    - _Requirements: 4.1_

  - [x] 5.7 Create `frontend/profile.html`
    - Read `user_id` from `new URLSearchParams(window.location.search).get('id')`
    - Fetch all three public endpoints in parallel; render name, streak stats, completed courses list, and certificates list
    - If user not found (all endpoints return empty/zero), display "Profile not found" message
    - Include a "Start your own learning journey" CTA linking to the signup page
    - Do NOT display email or any private field
    - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.10_

- [ ] 6. Checkpoint — Phase 3 complete
  - Ensure all tests pass. Verify `/profile/<user_id>` is accessible without auth and displays correct public data. Ask the user if questions arise.

- [x] 7. Phase 4: Course Search and Filter

  - [x] 7.1 Add search bar and filter buttons HTML to `dashboard.html` My Courses tab
    - Add `<input id="courseSearch" type="text" placeholder="Search courses...">` to the My Courses tab
    - Add filter buttons: All, In Progress, Completed, Not Started — each with a `data-filter` attribute
    - _Requirements: 5.1, 5.3_

  - [x] 7.2 Implement `filterCourses()` and `applyFilters()` in `dashboard.html`
    - Store the full loaded course list in `allCourses` (already used by "Studied Today" — ensure it is populated on course load)
    - Implement `filterCourses(courses, query, status)` as a pure function: filter by case-insensitive title match AND status match
    - Implement `applyFilters()` that reads `#courseSearch` value and `activeFilter`, calls `filterCourses`, and calls `renderCourseGrid(filtered)`
    - Track `activeFilter` variable; default to `'All'`
    - Wire `input` event on `#courseSearch` and `click` event on each filter button to `applyFilters()`
    - Highlight the active filter button with a CSS class
    - _Requirements: 5.2, 5.4, 5.5, 5.6, 5.7, 5.8_

  - [ ]* 7.3 Write property test for course filter correctness
    - **Property 10: Course filter correctness**
    - **Validates: Requirements 5.2, 5.4, 5.5**
    - Use fast-check; vary random course arrays, query strings, and status values; assert no course failing either condition appears in the result

  - [ ]* 7.4 Write property test for clearing search restoring status-filtered list
    - **Property 11: Clearing search is idempotent**
    - **Validates: Requirements 5.6**
    - Use fast-check; vary random course arrays and status filters; assert `filterCourses(courses, '', status)` returns the same result regardless of prior query

- [ ] 8. Checkpoint — Phase 4 complete
  - Ensure all tests pass. Verify search and filter work together in real time with no extra API calls. Ask the user if questions arise.

- [ ] 9. Phase 5: Push to GitHub
  - [x] 9.1 Stage and commit all changes
    - Run `git add -A` and `git commit -m "feat: JWT auth, studied today, streak alert, public profile, course search/filter"`
    - _Requirements: all_

  - [x] 9.2 Push to remote
    - Run `git push origin <current-branch>`
    - Confirm push succeeds with no conflicts

- [ ] 10. Final checkpoint — All phases complete
  - Ensure all tests pass across all phases. Ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for a faster MVP
- Each task references specific requirements for traceability
- Property tests use Hypothesis (Python backend) and fast-check (JS frontend)
- Public endpoints intentionally omit `jwt_required` — this is by design, not an oversight
- `allCourses` is shared state between Phase 2 (Studied Today) and Phase 4 (Search/Filter) — ensure it is populated before either feature runs
