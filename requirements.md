graph TD
    %% Personal Free-Course LMS Requirements
    
    A[Personal Free-Course LMS] --> B[User Management]
    A --> C[Course Management]
    A --> D[Progress Tracking]
    A --> E[Streak System]
    A --> F[Goals & Planning]
    A --> G[Certificate Vault]
    A --> H[Analytics & Insights]
    A --> I[AI Enhancement]
    A --> J[Gamification]

    %% User Management Module
    B --> B1[User Registration/Login]
    B --> B2[Profile Management]
    B --> B3[Skill Interests]
    B --> B4[Daily Learning Goals]
    B1 --> B1a[Email/Password Auth]
    B1 --> B1b[Social Login Optional]
    B2 --> B2a[Name & Email]
    B2 --> B2b[Profile Picture]
    B2 --> B2c[Learning Preferences]
    B3 --> B3a[Skill Categories Selection]
    B3 --> B3b[Experience Level]
    B4 --> B4a[Minutes per Day Target]
    B4 --> B4b[Weekly Hours Target]

    %% Course Management Module
    C --> C1[Add Course Links]
    C --> C2[Course Information]
    C --> C3[Course Organization]
    C --> C4[Course Status]
    C1 --> C1a[Manual URL Input]
    C1 --> C1b[Platform Detection]
    C1 --> C1c[Bulk Import]
    C2 --> C2a[Course Title]
    C2 --> C2b[Platform Source]
    C2 --> C2c[Instructor Name]
    C2 --> C2d[Estimated Duration]
    C2 --> C2e[Skill Category]
    C3 --> C3a[Course Library View]
    C3 --> C3b[Search & Filter]
    C3 --> C3c[Sort by Category/Status]
    C4 --> C4a[Not Started]
    C4 --> C4b[In Progress]
    C4 --> C4c[Completed]

    %% Progress Tracking Module
    D --> D1[Lesson Management]
    D --> D2[Progress Calculation]
    D --> D3[Time Tracking]
    D1 --> D1a[Lesson Checklist]
    D1 --> D1b[Manual Completion Toggle]
    D1 --> D1c[Notes per Lesson]
    D2 --> D2a[Auto Progress Percentage]
    D2 --> D2b[Course Completion Status]
    D2 --> D2c[Last Studied Date]
    D3 --> D3a[Session Time Logging]
    D3 --> D3b[Total Learning Hours]
    D3 --> D3c[Daily Time Tracking]

    %% Streak System Module
    E --> E1[Streak Calculation]
    E --> E2[Streak Visualization]
    E --> E3[Streak Motivation]
    E1 --> E1a[Daily Goal Validation]
    E1 --> E1b[Streak Counter Logic]
    E1 --> E1c[Reset on Miss Day]
    E2 --> E2a[Current Streak Display]
    E2 --> E2b[Longest Streak Record]
    E2 --> E2c[Monthly Calendar View]
    E3 --> E3a[Streak Reminders]
    E3 --> E3b[Recovery Suggestions]

    %% Goals & Planning Module
    F --> F1[Goal Setting]
    F --> F2[Goal Tracking]
    F --> F3[Deadline Management]
    F1 --> F1a[Daily Minutes Goal]
    F1 --> F1b[Weekly Hours Goal]
    F1 --> F1c[Course Completion Goals]
    F2 --> F2a[Progress vs Goal]
    F2 --> F2b[Goal Achievement Rate]
    F2 --> F2c[Goal History]
    F3 --> F3a[Course Deadlines]
    F3 --> F3b[Overdue Alerts]
    F3 --> F3c[Timeline Planning]

    %% Certificate Vault Module
    G --> G1[Certificate Storage]
    G --> G2[Certificate Management]
    G --> G3[Certificate Sharing]
    G1 --> G1a[File Upload]
    G1 --> G1b[Certificate Metadata]
    G1 --> G1c[Secure Storage]
    G2 --> G2a[Grid View Display]
    G2 --> G2b[Search Certificates]
    G2 --> G2c[Certificate Notes]
    G3 --> G3a[Export Options]
    G3 --> G3b[LinkedIn Integration]
    G3 --> G3c[Resume Ready Format]

    %% Analytics & Insights Module
    H --> H1[Learning Analytics]
    H --> H2[Progress Visualization]
    H --> H3[Performance Insights]
    H1 --> H1a[Total Learning Time]
    H1 --> H1b[Courses Completed Count]
    H1 --> H1c[Skill Distribution]
    H2 --> H2a[Weekly Consistency Graph]
    H2 --> H2b[Monthly Progress Charts]
    H2 --> H2c[Learning Patterns]
    H3 --> H3a[Most Active Days]
    H3 --> H3b[Learning Velocity]
    H3 --> H3c[Improvement Suggestions]

    %% AI Enhancement Module
    I --> I1[Smart Recommendations]
    I --> I2[Learning Path Optimization]
    I --> I3[Content Analysis]
    I --> I4[Personalized Insights]
    I1 --> I1a[Next Course Suggestions]
    I1 --> I1b[Skill-based Recommendations]
    I1 --> I1c[Trending Courses]
    I2 --> I2a[Optimal Learning Sequence]
    I2 --> I2b[Prerequisite Detection]
    I2 --> I2c[Learning Path Visualization]
    I3 --> I3a[Course Content Summarization]
    I3 --> I3b[Key Takeaways Extraction]
    I3 --> I3c[Difficulty Assessment]
    I4 --> I4a[Learning Style Analysis]
    I4 --> I4b[Performance Predictions]
    I4 --> I4c[Personalized Study Plans]

    %% Gamification Module
    J --> J1[Achievement System]
    J --> J2[Progress Celebrations]
    J --> J3[Motivation Features]
    J1 --> J1a[Learning Badges]
    J1 --> J1b[Milestone Rewards]
    J1 --> J1c[Achievement Gallery]
    J2 --> J2a[Completion Celebrations]
    J2 --> J2b[Streak Milestones]
    J2 --> J2c[Progress Sharing]
    J3 --> J3a[Daily Motivation Quotes]
    J3 --> J3b[Progress Reminders]
    J3 --> J3c[Success Stories]

    %% Technical Requirements
    K[Technical Architecture] --> K1[Frontend]
    K --> K2[Backend]
    K --> K3[Database]
    K --> K4[AI/ML Services]
    K --> K5[Security]

    K1 --> K1a[React.js SPA]
    K1 --> K1b[Responsive Design]
    K1 --> K1c[Chart.js for Analytics]
    K1 --> K1d[Progressive Web App]

    K2 --> K2a[Python Flask/Django]
    K2 --> K2b[RESTful APIs]
    K2 --> K2c[Background Tasks]
    K2 --> K2d[File Upload Handling]

    K3 --> K3a[User Profiles Table]
    K3 --> K3b[Courses Table]
    K3 --> K3c[Lessons Table]
    K3 --> K3d[Progress Tracking Table]
    K3 --> K3e[Streaks Table]
    K3 --> K3f[Certificates Table]
    K3 --> K3g[Goals Table]

    K4 --> K4a[OpenAI API Integration]
    K4 --> K4b[Content Analysis Service]
    K4 --> K4c[Recommendation Engine]
    K4 --> K4d[Natural Language Processing]

    K5 --> K5a[User Authentication]
    K5 --> K5b[Data Encryption]
    K5 --> K5c[Secure File Storage]
    K5 --> K5d[API Rate Limiting]

    %% Non-Functional Requirements
    L[Non-Functional Requirements] --> L1[Performance]
    L --> L2[Scalability]
    L --> L3[Usability]
    L --> L4[Reliability]

    L1 --> L1a[Page Load < 3 seconds]
    L1 --> L1b[API Response < 500ms]
    L1 --> L1c[Efficient Data Queries]

    L2 --> L2a[Support 10k+ Users]
    L2 --> L2b[Horizontal Scaling]
    L2 --> L2c[Database Optimization]

    L3 --> L3a[Intuitive Interface]
    L3 --> L3b[Mobile Responsive]
    L3 --> L3c[Accessibility Compliance]

    L4 --> L4a[99.9% Uptime]
    L4 --> L4b[Data Backup Strategy]
    L4 --> L4c[Error Handling]

    %% User Stories
    M[Key User Stories] --> M1[As a learner, I want to add course links so I can track all my learning in one place]
    M --> M2[As a learner, I want to see my progress so I stay motivated]
    M --> M3[As a learner, I want streak tracking so I build consistent habits]
    M --> M4[As a learner, I want AI recommendations so I discover relevant courses]
    M --> M5[As a learner, I want certificate storage so I can showcase achievements]
    M --> M6[As a learner, I want analytics so I understand my learning patterns]

    %% Success Metrics
    N[Success Metrics] --> N1[User Engagement]
    N --> N2[Learning Outcomes]
    N --> N3[Platform Growth]

    N1 --> N1a[Daily Active Users]
    N1 --> N1b[Session Duration]
    N1 --> N1c[Feature Usage Rate]

    N2 --> N2a[Course Completion Rate]
    N2 --> N2b[Learning Streak Length]
    N2 --> N2c[Goal Achievement Rate]

    N3 --> N3a[User Retention Rate]
    N3 --> N3b[Courses Added per User]
    N3 --> N3c[Certificate Upload Rate]

    %% Styling
    classDef moduleBox fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef featureBox fill:#f3e5f5,stroke:#4a148c,stroke-width:1px
    classDef techBox fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    classDef metricBox fill:#fff3e0,stroke:#e65100,stroke-width:2px

    class A,B,C,D,E,F,G,H,I,J moduleBox
    class K,L techBox
    class M,N metricBox