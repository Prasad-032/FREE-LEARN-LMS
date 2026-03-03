# Personal Free-Course Learning Management System (LMS)
## Design Document

### Project Overview
A web-based platform that helps self-learners organize, track, and manage their learning journey across multiple free online course platforms (YouTube, Google, Microsoft Learn, etc.) without hosting any content.

### Core Philosophy
- **Manual-first progress tracking** - Users control their learning data
- **Platform-independent** - Works with any free course platform
- **Privacy-respecting** - No content scraping or unauthorized access
- **Motivation-focused** - Gamification through streaks and goals

---

## Design System

### Color Palette
- **Primary**: #4F46E5 (Indigo) - Action buttons, links
- **Secondary**: #10B981 (Emerald) - Success states, progress
- **Accent**: #F59E0B (Amber) - Streaks, achievements
- **Neutral**: #6B7280 (Gray) - Text, borders
- **Background**: #F9FAFB (Light Gray) - Page backgrounds
- **Surface**: #FFFFFF (White) - Cards, modals

### Typography
- **Headings**: Inter, Bold (24px, 20px, 18px)
- **Body**: Inter, Regular (16px, 14px)
- **Captions**: Inter, Medium (12px)

### Components
- **Cards**: Rounded corners (8px), subtle shadow, white background
- **Buttons**: Rounded (6px), medium padding, clear hierarchy
- **Progress bars**: Rounded, gradient fills, percentage labels
- **Icons**: Heroicons or similar, consistent 20px/24px sizes

---

## Screen Wireframes

### 1. Authentication & Onboarding

#### Login Screen
```
┌─────────────────────────────────────┐
│              LearnTrack             │
│         [Logo/Icon]                 │
│                                     │
│  ┌─────────────────────────────┐    │
│  │ Email                       │    │
│  └─────────────────────────────┘    │
│  ┌─────────────────────────────┐    │
│  │ Password                    │    │
│  └─────────────────────────────┘    │
│                                     │
│  [     Sign In     ]               │
│                                     │
│  Don't have an account? Sign Up     │
└─────────────────────────────────────┘
```

#### Onboarding Step 1: Interests
```
┌─────────────────────────────────────┐
│  Welcome! What do you want to learn?│
│                                     │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │
│  │ 💻  │ │ ☁️  │ │ 🎨  │ │ 📊  │   │
│  │Code │ │Cloud│ │Design│ │Data │   │
│  └─────┘ └─────┘ └─────┘ └─────┘   │
│                                     │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │
│  │ 🤖  │ │ 📱  │ │ 🔒  │ │ 📈  │   │
│  │ AI  │ │Mobile│ │Cyber │ │Business│ │
│  └─────┘ └─────┘ └─────┘ └─────┘   │
│                                     │
│              [Continue]             │
└─────────────────────────────────────┘
```

#### Onboarding Step 2: Daily Goal
```
┌─────────────────────────────────────┐
│    Set your daily learning goal     │
│                                     │
│  How many minutes per day?          │
│                                     │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │
│  │ 15  │ │ 30  │ │ 45  │ │ 60  │   │
│  │ min │ │ min │ │ min │ │ min │   │
│  └─────┘ └─────┘ └─────┘ └─────┘   │
│                                     │
│  ┌─────────────────────────────┐    │
│  │ Custom: ___ minutes         │    │
│  └─────────────────────────────┘    │
│                                     │
│              [Get Started]          │
└─────────────────────────────────────┘
```

### 2. Main Dashboard

```
┌─────────────────────────────────────────────────────────────┐
│ LearnTrack    🔍 Search    🔔 Notifications    👤 Profile   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Good morning, Alex! 👋                                      │
│                                                             │
│ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│ │    🔥 7     │ │   📚 12     │ │   ✅ 3      │           │
│ │ Day Streak  │ │ Courses     │ │ Completed   │           │
│ └─────────────┘ └─────────────┘ └─────────────┘           │
│                                                             │
│ Today's Goal: 30 minutes                                    │
│ ████████████░░░░ 75% (22/30 min)                           │
│                                                             │
│ ┌─ Continue Learning ──────────────────────────────────┐    │
│ │                                                      │    │
│ │ ┌──────────────────────────────────────────────────┐ │    │
│ │ │ React Complete Course        YouTube    ████░ 80%│ │    │
│ │ │ Last studied: 2 hours ago              [Continue]│ │    │
│ │ └──────────────────────────────────────────────────┘ │    │
│ │                                                      │    │
│ │ ┌──────────────────────────────────────────────────┐ │    │
│ │ │ AWS Cloud Practitioner      AWS Learn  ██░░░ 45%│ │    │
│ │ │ Last studied: Yesterday                [Continue]│ │    │
│ │ └──────────────────────────────────────────────────┘ │    │
│ │                                                      │    │
│ └──────────────────────────────────────────────────────┘    │
│                                                             │
│ ┌─ This Week's Activity ───────────────────────────────┐    │
│ │     ▄                                                │    │
│ │   ▄ █     ▄                                          │    │
│ │ ▄ █ █ ▄ ▄ █ ▄ ▄                                      │    │
│ │ M T W T F S S                                        │    │
│ └──────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

### 3. Add Course Screen

```
┌─────────────────────────────────────────────────────────────┐
│ ← Back                    Add New Course                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Course Details                                              │
│                                                             │
│ Course Name *                                               │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ React Complete Course for Beginners                     │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Platform *                                                  │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ YouTube                                    ▼             │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Course URL *                                                │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ https://youtube.com/playlist?list=...                   │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Category *                                                  │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Programming                            ▼                 │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────┐ ┌─────────────────────────────────────┐ │
│ │ Total Lessons   │ │ Estimated Duration                  │ │
│ │ ┌─────────────┐ │ │ ┌─────────────────────────────────┐ │ │
│ │ │ 25          │ │ │ │ 8 hours                         │ │ │
│ │ └─────────────┘ │ │ └─────────────────────────────────┘ │ │
│ └─────────────────┘ └─────────────────────────────────────┘ │
│                                                             │
│ Start Date                                                  │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 📅 Today                               ▼                │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ℹ️ Progress will be tracked manually as you complete lessons │
│                                                             │
│                    [Add Course]                             │
└─────────────────────────────────────────────────────────────┘
```

### 4. My Courses Screen

```
┌─────────────────────────────────────────────────────────────┐
│ My Courses                                    [+ Add Course] │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Filters: [All] [In Progress] [Completed] [Not Started]      │
│ Categories: [All] [Programming] [Cloud] [Design] [AI]       │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ React Complete Course                    YouTube         │ │
│ │ Programming • Started 3 days ago                        │ │
│ │ ████████████████░░░░ 80% Complete                       │ │
│ │ [Open Course] [View Progress]                           │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ AWS Cloud Practitioner                   AWS Learn      │ │
│ │ Cloud • Started 1 week ago                              │ │
│ │ ████████░░░░░░░░░░░░ 45% Complete                        │ │
│ │ [Open Course] [View Progress]                           │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Python for Beginners                     YouTube        │ │
│ │ Programming • Completed 2 weeks ago                     │ │
│ │ ████████████████████ 100% Complete ✅                   │ │
│ │ [View Certificate] [View Progress]                      │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ UI/UX Design Fundamentals               Coursera        │ │
│ │ Design • Not Started                                    │ │
│ │ ░░░░░░░░░░░░░░░░░░░░ 0% Complete                         │ │
│ │ [Start Course] [View Details]                           │ │
│ └─────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

### 5. Course Detail & Progress Screen

```
┌─────────────────────────────────────────────────────────────┐
│ ← Back to Courses                                           │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ React Complete Course for Beginners                         │
│ YouTube • Programming • Started 3 days ago                  │
│                                                             │
│ Overall Progress                                            │
│ ████████████████░░░░ 80% Complete (20/25 lessons)          │
│                                                             │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ │
│ │ Time Spent      │ │ Last Studied    │ │ Streak          │ │
│ │ 6.5 hours       │ │ 2 hours ago     │ │ 3 days          │ │
│ └─────────────────┘ └─────────────────┘ └─────────────────┘ │
│                                                             │
│ Lessons Checklist                                           │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ ✅ 1. Introduction to React                             │ │
│ │ ✅ 2. Setting up Development Environment                │ │
│ │ ✅ 3. JSX Basics                                        │ │
│ │ ✅ 4. Components and Props                              │ │
│ │ ✅ 5. State Management                                  │ │
│ │ ⬜ 6. Event Handling                                    │ │
│ │ ⬜ 7. Conditional Rendering                             │ │
│ │ ⬜ 8. Lists and Keys                                    │ │
│ │ ⬜ 9. Forms in React                                    │ │
│ │ ⬜ 10. useEffect Hook                                   │ │
│ │ ... (15 more lessons)                                   │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ [Mark Today's Learning Done] [Open Course]                  │
└─────────────────────────────────────────────────────────────┘
```

### 6. Course Viewing Page (In-App Browser)

```
┌─────────────────────────────────────────────────────────────┐
│ ← Back │ React Complete Course │ YouTube │ ⏱️ 00:15:32      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │                                                         │ │
│ │              [EMBEDDED COURSE CONTENT]                  │ │
│ │                                                         │ │
│ │            YouTube Video Player Here                    │ │
│ │                                                         │ │
│ │                                                         │ │
│ │                                                         │ │
│ │                                                         │ │
│ │                                                         │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Current Lesson: Event Handling (6/25)                      │
│                                                             │
│ [✅ Mark Lesson Complete] [🔗 Open in External Browser]     │
│                                                             │
│ ⚠️ If content doesn't load, some platforms block embedding. │
│    Use "Open in External Browser" to continue learning.    │
└─────────────────────────────────────────────────────────────┘
```

### 7. Streak & Consistency Screen

```
┌─────────────────────────────────────────────────────────────┐
│ Learning Streak & Consistency                               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│                    🔥 Current Streak                        │
│                        7 Days                               │
│                                                             │
│                   🏆 Longest Streak                         │
│                       14 Days                               │
│                                                             │
│ Learning Calendar                                           │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │        January 2026                                     │ │
│ │ S  M  T  W  T  F  S                                     │ │
│ │          1  2  3  4                                     │ │
│ │ 5  6  7  8  9 10 11                                     │ │
│ │12 13 14 15 16 17 18                                     │ │
│ │19 🔥 🔥 🔥 🔥 🔥 🔥                                     │ │
│ │26 27 28 29 30 31                                        │ │
│ │                                                         │ │
│ │ 🔥 = Learning Day   ⭕ = Goal Missed                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ This Week's Goals                                           │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Monday    ✅ 35/30 min                                  │ │
│ │ Tuesday   ✅ 45/30 min                                  │ │
│ │ Wednesday ✅ 30/30 min                                  │ │
│ │ Thursday  ✅ 40/30 min                                  │ │
│ │ Friday    ✅ 25/30 min                                  │ │
│ │ Saturday  ✅ 50/30 min                                  │ │
│ │ Sunday    🎯 22/30 min (In Progress)                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ 💪 "Consistency is key! You're building a great habit!"    │
└─────────────────────────────────────────────────────────────┘
```

### 8. Certificates Vault Screen

```
┌─────────────────────────────────────────────────────────────┐
│ Certificates Vault                        [📤 Upload New]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ Filter by: [All] [Programming] [Cloud] [Design] [AI]        │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 📜                                                      │ │
│ │ Python for Beginners Certificate                       │ │
│ │ YouTube • Completed: Jan 10, 2026                      │ │
│ │ [👁️ View] [📥 Download] [🗑️ Delete]                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 🏆                                                      │ │
│ │ JavaScript Fundamentals                                 │ │
│ │ freeCodeCamp • Completed: Dec 28, 2025                 │ │
│ │ [👁️ View] [📥 Download] [🗑️ Delete]                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ ☁️                                                      │ │
│ │ AWS Cloud Practitioner                                  │ │
│ │ AWS Learn • Completed: Dec 15, 2025                    │ │
│ │ [👁️ View] [📥 Download] [🗑️ Delete]                    │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Total Certificates: 3                                       │
│ Most Recent: Python for Beginners (6 days ago)             │
└─────────────────────────────────────────────────────────────┘
```

### 9. Learning Analytics Screen

```
┌─────────────────────────────────────────────────────────────┐
│ Learning Analytics                                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ │
│ │ Total Hours     │ │ Courses Done    │ │ Consistency     │ │
│ │ 47.5 hours      │ │ 3 completed     │ │ 85% this month  │ │
│ └─────────────────┘ └─────────────────┘ └─────────────────┘ │
│                                                             │
│ Learning by Category                                        │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Programming    ████████████████░░░░ 65%                 │ │
│ │ Cloud          ████████░░░░░░░░░░░░ 25%                 │ │
│ │ Design         ████░░░░░░░░░░░░░░░░ 10%                 │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Weekly Learning Time                                        │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │     ▄                                                   │ │
│ │   ▄ █     ▄                                             │ │
│ │ ▄ █ █ ▄ ▄ █ ▄ ▄                                         │ │
│ │ Week 1  Week 2  Week 3  Week 4                          │ │
│ │ 8.5h    12.2h   9.8h    11.1h                           │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Platform Usage                                              │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ YouTube        ████████████████████ 45%                 │ │
│ │ AWS Learn      ████████████░░░░░░░░ 30%                 │ │
│ │ freeCodeCamp   ████████░░░░░░░░░░░░ 20%                 │ │
│ │ Coursera       ██░░░░░░░░░░░░░░░░░░ 5%                  │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ 🎯 Goal Achievement: 28/30 days this month                  │
└─────────────────────────────────────────────────────────────┘
```

### 10. Profile & Goal Management Screen

```
┌─────────────────────────────────────────────────────────────┐
│ Profile & Settings                                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ 👤 Alex Johnson                            [Edit Profile]│ │
│ │ alex.johnson@email.com                                  │ │
│ │ Learning since: December 2025                           │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Learning Goals                                              │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ Daily Goal                                              │ │
│ │ ┌─────────────────────────────────────────────────────┐ │ │
│ │ │ 30 minutes per day                         ▼        │ │ │
│ │ └─────────────────────────────────────────────────────┘ │ │
│ │                                                         │ │
│ │ Weekly Goal                                             │ │
│ │ ┌─────────────────────────────────────────────────────┐ │ │
│ │ │ 3.5 hours per week                         ▼        │ │ │
│ │ └─────────────────────────────────────────────────────┘ │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Learning Interests                                          │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ ✅ Programming    ✅ Cloud Computing                    │ │
│ │ ⬜ AI/ML          ⬜ Data Science                       │ │
│ │ ⬜ Design         ⬜ Mobile Development                 │ │
│ │ ⬜ Cybersecurity  ⬜ Business                          │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ Learning Summary                                            │
│ ┌─────────────────────────────────────────────────────────┐ │
│ │ • Total courses: 12                                     │ │
│ │ • Completed: 3                                          │ │
│ │ • In progress: 4                                        │ │
│ │ • Total learning time: 47.5 hours                       │ │
│ │ • Current streak: 7 days                                │ │
│ │ • Certificates earned: 3                                │ │
│ └─────────────────────────────────────────────────────────┘ │
│                                                             │
│ [Save Changes] [Export Data] [Delete Account]               │
└─────────────────────────────────────────────────────────────┘
```

### 11. Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    System Architecture                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ ┌─────────────────┐                                         │
│ │   User Device   │                                         │
│ │  (Web/Mobile)   │                                         │
│ └─────────┬───────┘                                         │
│           │                                                 │
│           │ HTTPS                                           │
│           ▼                                                 │
│ ┌─────────────────┐                                         │
│ │  Frontend UI    │                                         │
│ │ (React/Vue/JS)  │                                         │
│ └─────────┬───────┘                                         │
│           │                                                 │
│           │ REST API                                        │
│           ▼                                                 │
│ ┌─────────────────┐                                         │
│ │  Backend APIs   │                                         │
│ │ (Node.js/Python)│                                         │
│ └─────────┬───────┘                                         │
│           │                                                 │
│           │ Database Queries                                │
│           ▼                                                 │
│ ┌─────────────────┐                                         │
│ │    Database     │                                         │
│ │ (PostgreSQL/    │                                         │
│ │   MongoDB)      │                                         │
│ │                 │                                         │
│ │ Tables:         │                                         │
│ │ • Users         │                                         │
│ │ • Courses       │                                         │
│ │ • Progress      │                                         │
│ │ • Streaks       │                                         │
│ │ • Certificates  │                                         │
│ └─────────────────┘                                         │
│                                                             │
│ External Course Platforms (No API Integration):             │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ │
│ │    YouTube      │ │   AWS Learn     │ │  freeCodeCamp   │ │
│ │                 │ │                 │ │                 │ │
│ │ User accesses   │ │ User accesses   │ │ User accesses   │ │
│ │ via links       │ │ via links       │ │ via links       │ │
│ └─────────────────┘ └─────────────────┘ └─────────────────┘ │
│                                                             │
│ Data Flow:                                                  │
│ 1. User adds course links manually                          │
│ 2. Progress tracked manually by user                        │
│ 3. Analytics generated from user input                      │
│ 4. No content scraping or unauthorized access               │
└─────────────────────────────────────────────────────────────┘
```

---

## Technical Implementation Notes

### Frontend Framework
- **React** with TypeScript for type safety
- **Tailwind CSS** for rapid UI development
- **React Router** for navigation
- **Chart.js** or **Recharts** for analytics visualization

### Backend Technology
- **Node.js** with Express.js
- **JWT** for authentication
- **bcrypt** for password hashing
- **multer** for certificate file uploads

### Database Schema
```sql
-- Users table
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  name VARCHAR(255) NOT NULL,
  daily_goal_minutes INTEGER DEFAULT 30,
  interests TEXT[],
  created_at TIMESTAMP DEFAULT NOW()
);

-- Courses table
CREATE TABLE courses (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  title VARCHAR(255) NOT NULL,
  platform VARCHAR(100) NOT NULL,
  url TEXT NOT NULL,
  category VARCHAR(100) NOT NULL,
  total_lessons INTEGER,
  estimated_duration_hours DECIMAL,
  start_date DATE,
  status VARCHAR(50) DEFAULT 'not_started',
  created_at TIMESTAMP DEFAULT NOW()
);

-- Progress table
CREATE TABLE progress (
  id SERIAL PRIMARY KEY,
  course_id INTEGER REFERENCES courses(id),
  lesson_number INTEGER NOT NULL,
  completed BOOLEAN DEFAULT FALSE,
  completed_at TIMESTAMP,
  time_spent_minutes INTEGER DEFAULT 0
);

-- Learning sessions table
CREATE TABLE learning_sessions (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  course_id INTEGER REFERENCES courses(id),
  date DATE NOT NULL,
  minutes_studied INTEGER NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Certificates table
CREATE TABLE certificates (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  course_id INTEGER REFERENCES courses(id),
  file_path VARCHAR(255),
  upload_date TIMESTAMP DEFAULT NOW()
);
```

### Key Features Implementation

#### Manual Progress Tracking
- Checkbox-based lesson completion
- Time tracking via user input or timer
- No automated content analysis

#### Streak Calculation
- Daily learning sessions determine streak
- Configurable minimum daily minutes
- Calendar visualization of learning days

#### External Course Integration
- iframe embedding with fallback to external links
- No API dependencies on course platforms
- User-provided course metadata

#### Privacy & Security
- Local data storage only
- No content scraping
- User controls all learning data
- GDPR-compliant data export/deletion

---

## Development Phases

### Phase 1: MVP (Hackathon Scope)
- User authentication
- Course addition and listing
- Basic progress tracking
- Simple dashboard with streaks

### Phase 2: Enhanced Features
- Analytics dashboard
- Certificate management
- Goal setting and tracking
- Mobile responsiveness

### Phase 3: Advanced Features
- Social features (optional sharing)
- Learning recommendations
- Advanced analytics
- API for third-party integrations

---

## Success Metrics

### User Engagement
- Daily active users
- Average session duration
- Course completion rates
- Streak maintenance

### Learning Outcomes
- Time spent learning per user
- Number of courses completed
- Certificate uploads
- Goal achievement rates

### Platform Growth
- User registration rate
- Course addition frequency
- Platform diversity (YouTube, AWS, etc.)
- User retention rates

---

This design provides a comprehensive, hackathon-ready solution that respects platform boundaries while delivering real value to self-learners. The manual-first approach ensures privacy and simplicity while still providing powerful tracking and motivation features.