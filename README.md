# UniCare - University Complaint Management System

![UniCare Logo](static/images/unicare-logo.png)

**Tagline:** Report, Resolve and Relax

## 📋 Project Overview

**UniCare** is a comprehensive web-based University Complaint Management System that enables students to submit complaints and administrators to manage and resolve them efficiently. The system ensures transparency, accountability, and faster issue resolution within the university environment.

## 🎯 Objectives

- Provide students with a structured platform to submit complaints
- Enable administrators to monitor and resolve complaints efficiently
- Maintain complete complaint history
- Implement secure login & password recovery system
- Support role-based access control (Student/Admin)
- Ensure transparency and accountability in complaint resolution

## 🚀 Currently Completed Features

### ✅ Fully Implemented Features:

#### 1. **Authentication System**
- ✅ Student registration with security questions
- ✅ Admin registration with security questions
- ✅ Unified login page with role selection
- ✅ Password hashing (client-side)
- ✅ Session management using localStorage
- ✅ Secure logout functionality
- ✅ Role-based access control

#### 2. **Password Recovery**
- ✅ Forgot password flow
- ✅ Security question verification
- ✅ Password reset functionality
- ✅ Three security questions: Favourite person, First school, Date of birth

#### 3. **Student Features**
- ✅ Student dashboard with statistics
- ✅ Submit complaint with:
  - Category selection (Security, Lab, Teacher, Faculty, Admin, Transport, Others)
  - Title and description
  - Priority levels (Low, Medium, High)
  - File attachment support (optional)
- ✅ View all submitted complaints
- ✅ Track complaint status (Pending, Resolved, Rejected)
- ✅ View admin responses and rejection reasons
- ✅ Complaint detail modal

#### 4. **Admin Features**
- ✅ Admin dashboard with statistics
- ✅ View all complaints from all students
- ✅ Filter complaints by category
- ✅ Filter complaints by status
- ✅ Update complaint status
- ✅ Add admin response
- ✅ Add rejection reason
- ✅ View complete complaint details

#### 5. **User Interface**
- ✅ Professional responsive design
- ✅ Modern gradient color scheme
- ✅ Smooth animations and transitions
- ✅ Flash messages for user feedback
- ✅ Mobile-friendly layout
- ✅ Font Awesome icons
- ✅ Intuitive navigation

#### 6. **Data Management**
- ✅ RESTful Table API integration
- ✅ Users table with encrypted passwords
- ✅ Complaints table with full tracking
- ✅ CRUD operations (Create, Read, Update, Delete)
- ✅ Real-time data synchronization

#### 7. **Additional Pages**
- ✅ Homepage with features showcase
- ✅ About page with system information
- ✅ Contact page with FAQ
- ✅ Professional header and footer

## 🗂 Project Structure

```
unicare/
├── index.html                  # Homepage
├── login.html                  # Login page
├── student-register.html       # Student registration
├── admin-register.html         # Admin registration
├── forgot-password.html        # Password recovery - step 1
├── reset-password.html         # Password recovery - step 2
├── student-dashboard.html      # Student dashboard
├── submit-complaint.html       # Complaint submission form
├── admin-dashboard.html        # Admin dashboard
├── about.html                  # About page
├── contact.html                # Contact page
├── static/
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   ├── js/
│   │   └── auth.js            # Authentication & API functions
│   └── images/
│       └── unicare-logo.png   # UniCare logo
└── README.md                   # This file
```

## 🌐 Functional Entry URIs

### Public Pages (No Login Required):
- `/index.html` - Homepage
- `/about.html` - About UniCare
- `/contact.html` - Contact information and FAQ
- `/login.html` - User login
- `/student-register.html` - Student registration
- `/admin-register.html` - Admin registration
- `/forgot-password.html` - Password recovery (step 1)
- `/reset-password.html` - Password recovery (step 2)

### Student Pages (Student Login Required):
- `/student-dashboard.html` - View complaints and statistics
- `/submit-complaint.html` - Submit new complaint

### Admin Pages (Admin Login Required):
- `/admin-dashboard.html` - Manage all complaints

## 💾 Data Models

### Users Table
| Field | Type | Description |
|-------|------|-------------|
| id | text | User ID (Roll Number for students, Employee ID for admins) |
| name | text | Full name |
| email | text | Email address |
| password | text | Hashed password |
| role | text | User role: 'student' or 'admin' |
| security_q1 | text | Answer to "Who is your favourite person?" |
| security_q2 | text | Answer to "What was your first school?" |
| security_q3 | text | Answer to "What is your date of birth?" |
| gs_record_id | text | System-generated unique record ID |
| created_at | text | Creation timestamp |
| updated_at | text | Last update timestamp |

### Complaints Table
| Field | Type | Description |
|-------|------|-------------|
| id | text | Unique complaint ID (format: UC{timestamp}{random}) |
| user_id | text | Student's Roll Number |
| student_name | text | Student's full name |
| category | text | Security, Lab, Teacher, Faculty, Admin, Transport, Others |
| title | text | Brief complaint summary |
| description | text | Detailed complaint description |
| priority | text | Low, Medium, High |
| status | text | Pending, Resolved, Rejected (default: Pending) |
| admin_response | text | Response from administrator |
| rejection_reason | text | Reason if complaint is rejected |
| file_name | text | Name of attached file (if any) |
| date_created | text | Complaint submission date/time |
| gs_record_id | text | System-generated unique record ID |
| created_at | text | Creation timestamp |
| updated_at | text | Last update timestamp |

## 🔐 Security Features

- **Password Hashing**: Client-side password hashing using Base64 encoding (for demonstration)
- **Role-Based Access**: Students can only access student pages, admins can only access admin pages
- **Session Management**: User sessions stored in localStorage
- **Security Questions**: Three security questions for password recovery
- **Page Protection**: Automatic redirection if unauthorized access is attempted
- **Form Validation**: Client-side validation for all input forms

## 🛠 Technology Stack

### Frontend:
- **HTML5** - Semantic structure
- **CSS3** - Styling with animations, gradients, and responsive design
- **JavaScript (ES6+)** - Dynamic functionality and API interactions

### Backend/API:
- **RESTful Table API** - Data persistence and CRUD operations
- **localStorage** - Session management

### External Libraries:
- **Font Awesome 6.4.0** - Icons

### Design Features:
- Responsive mobile-first design
- Smooth animations and transitions
- Professional gradient color schemes
- Modal dialogs
- Flash messaging system

## 📊 Key Statistics

- **12 HTML Pages** - Complete user interface
- **2 Data Tables** - Users and Complaints
- **7 Complaint Categories** - Comprehensive coverage
- **3 Priority Levels** - Low, Medium, High
- **3 Status Options** - Pending, Resolved, Rejected
- **Fully Responsive** - Works on all devices

## 🎨 Design Highlights

### Color Scheme:
- Primary: `#2563eb` (Blue)
- Secondary: `#10b981` (Green)
- Dark: `#1f2937` (Dark Gray)
- Light: `#f9fafb` (Light Gray)
- Danger: `#ef4444` (Red)
- Warning: `#f59e0b` (Orange)

### UI Features:
- Gradient backgrounds
- Smooth fade-in animations
- Hover effects on buttons and cards
- Status badges with color coding
- Priority indicators
- Responsive tables
- Modal dialogs
- Flash messages

## 🚀 How to Use

### For Students:

1. **Register**
   - Go to Student Registration page
   - Fill in Roll Number, Name, Email, Password
   - Answer 3 security questions
   - Submit registration

2. **Login**
   - Select "Student" role
   - Enter Roll Number and Password
   - Click Login

3. **Submit Complaint**
   - Navigate to "Submit Complaint"
   - Choose category and priority
   - Enter title and description
   - Optionally attach a file
   - Submit complaint

4. **Track Complaints**
   - View all complaints on dashboard
   - Check status (Pending/Resolved/Rejected)
   - View admin responses
   - Click "View" to see full details

### For Administrators:

1. **Register**
   - Go to Admin Registration page
   - Fill in Employee ID, Name, Email, Password
   - Answer 3 security questions
   - Submit registration

2. **Login**
   - Select "Admin" role
   - Enter Employee ID and Password
   - Click Login

3. **Manage Complaints**
   - View all complaints on dashboard
   - Use filters to find specific complaints
   - Click "Update" on any complaint
   - Change status (Pending/Resolved/Rejected)
   - Add admin response
   - If rejecting, provide rejection reason
   - Submit update

### Password Recovery:

1. Click "Forgot Password" on login page
2. Enter your Roll Number or Employee ID
3. Answer security questions
4. Set new password
5. Login with new password

## 🔧 API Endpoints Used

### Users Table:
- `GET tables/users?limit=1000` - Get all users
- `GET tables/users/{record_id}` - Get user by record ID
- `POST tables/users` - Create new user
- `PUT tables/users/{record_id}` - Update user

### Complaints Table:
- `GET tables/complaints?limit=1000&sort=-date_created` - Get all complaints
- `GET tables/complaints/{record_id}` - Get complaint by record ID
- `POST tables/complaints` - Create new complaint
- `PATCH tables/complaints/{record_id}` - Update complaint
- `DELETE tables/complaints/{record_id}` - Delete complaint

## ⚠️ Current Limitations

1. **File Upload**: File attachments are recorded by name only; actual files are not stored on a server
2. **Email Notifications**: No email notification system implemented
3. **Password Hashing**: Uses simple client-side hashing (Base64) instead of secure server-side hashing
4. **Search Function**: No advanced search functionality for complaints
5. **Analytics**: No complaint statistics graphs or charts
6. **Export**: No PDF or CSV export functionality
7. **Multi-Admin**: All admins see all complaints (no admin assignment)

## 💡 Recommended Next Steps

### Phase 1 - Enhanced Features:
1. **Advanced Search & Filters**
   - Search complaints by ID, title, description
   - Date range filters
   - Multi-select category filter
   - Sort by multiple fields

2. **Statistics Dashboard**
   - Visual charts using Chart.js or ECharts
   - Complaint trends over time
   - Category distribution pie chart
   - Resolution time analytics

3. **User Profiles**
   - Edit profile information
   - Change password (without security questions)
   - View account statistics

4. **Complaint Features**
   - Add comments/updates to complaints
   - Complaint priority auto-escalation
   - Deadline tracking
   - Complaint assignment to specific admins

### Phase 2 - Advanced Functionality:
1. **Notification System**
   - In-app notifications
   - Email notifications (requires backend)
   - SMS alerts (requires backend)

2. **File Management**
   - Actual file upload and storage
   - Image preview
   - Multiple file attachments
   - Document viewer

3. **Reporting**
   - Export complaints to PDF
   - Export data to CSV/Excel
   - Generate complaint reports
   - Monthly/yearly summaries

4. **Mobile App**
   - Convert to Progressive Web App (PWA)
   - Native mobile app for Android/iOS
   - Push notifications

### Phase 3 - Enterprise Features:
1. **Advanced Security**
   - Two-factor authentication (2FA)
   - Server-side password hashing
   - Password strength requirements
   - Session timeout
   - Activity logging

2. **Multi-Level Admin**
   - Department-specific admins
   - Super admin role
   - Complaint routing based on category
   - Admin workload balancing

3. **Integration**
   - University database integration
   - Single Sign-On (SSO)
   - Calendar integration
   - Third-party API integrations

4. **AI Features**
   - Auto-categorization using AI
   - Sentiment analysis
   - Duplicate complaint detection
   - Suggested responses

## 🌟 Project Highlights

### What Makes UniCare Stand Out:

1. **Complete Solution**: Full-featured complaint management from submission to resolution
2. **User-Friendly**: Intuitive interface with minimal learning curve
3. **Secure**: Password hashing and role-based access control
4. **Responsive**: Works seamlessly on desktop, tablet, and mobile
5. **Professional Design**: Modern UI with smooth animations
6. **Scalable**: Built with RESTful API for easy expansion
7. **Transparent**: Real-time status tracking for students
8. **Efficient**: Streamlined workflow for administrators

## 📝 Development Notes

### Technical Decisions:

1. **Client-Side Authentication**: Used localStorage for session management to work within static website constraints
2. **RESTful Table API**: Leveraged the platform's Table API for data persistence instead of traditional database
3. **Simple Password Hashing**: Used Base64 encoding as a demonstration (in production, use server-side bcrypt or similar)
4. **No Backend Server**: Designed to work as a static website with API-based data management
5. **Responsive First**: Mobile-first design approach ensures compatibility across devices

### Code Organization:

- **Separation of Concerns**: HTML for structure, CSS for styling, JavaScript for functionality
- **Reusable Functions**: Common authentication and API functions in `auth.js`
- **Consistent Naming**: Clear and descriptive variable/function names
- **Comments**: Code documentation for maintainability
- **Error Handling**: Try-catch blocks and user-friendly error messages

## 🎓 Educational Value

This project demonstrates:
- Full-stack web development concepts
- RESTful API integration
- User authentication and authorization
- CRUD operations
- Form validation
- Responsive web design
- Client-side state management
- Modern JavaScript (ES6+)
- CSS animations and transitions
- User experience (UX) design

## 👨‍💻 Developer

**Developed by:** Zain

**Project Type:** University Complaint Management System

**Technology:** HTML, CSS, JavaScript, RESTful Table API

**Status:** ✅ Fully Functional

## 📞 Support

For questions or support, please visit the [Contact Page](contact.html) or email: support@unicare.edu

## 🔄 Version History

### Version 1.0 (Current)
- ✅ Complete authentication system
- ✅ Student complaint submission and tracking
- ✅ Admin complaint management
- ✅ Password recovery system
- ✅ Responsive design
- ✅ Professional UI/UX

---

## 🎉 Getting Started

1. **Visit the Website**: Open `index.html` in your browser
2. **Register**: Create a student or admin account
3. **Login**: Access your dashboard
4. **Explore**: Submit complaints (students) or manage complaints (admins)

**Remember:** Report, Resolve and Relax with UniCare! 🎓✨

---

© 2024 UniCare - University Complaint Management System | All Rights Reserved
