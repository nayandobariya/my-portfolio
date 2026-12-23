from datetime import date

ABOUT = {
    "title": "Software Developer | Full-Stack Developer | SaaS Builder",
    "description": (
        "I build web applications, backend systems and SaaS products that solve real-world "
        "business problems — inventory, invoices, orders, manufacturing workflows, and the "
        "operational details that spreadsheets stop handling well.\n\n"
        "I previously worked as a Software Developer at i Vision Infotech in Ahmedabad "
        "(Dec 2025 – Mar 2026), building Django/DRF + React.js applications, Celery/Redis "
        "background workflows, WebSockets and AI/ML resume-matching features. Alongside that, "
        "I work on Woodix (a multi-tenant SaaS ERP platform from NayNat Technologies) and "
        "independent full-stack projects.\n\n"
        "I completed my Bachelor of Computer Applications (BCA) at Lok Jagruti Kendra "
        "University (LJKU, Ahmedabad) with a 7.50 CGPA (Jul 2023 – May 2026), and I am "
        "currently pursuing a Master of Computer Applications (MCA)."
    ),
}

# `level` is stored purely for backward compatibility with the existing schema.
# Public templates do NOT display fake proficiency percentages.
SKILLS = [
    # Frontend
    {"name": "HTML5", "level": 100, "category": "Frontend", "order": 1, "featured": True},
    {"name": "CSS3", "level": 100, "category": "Frontend", "order": 2, "featured": True},
    {"name": "JavaScript", "level": 100, "category": "Frontend", "order": 3, "featured": True},
    {"name": "React.js", "level": 100, "category": "Frontend", "order": 4, "featured": True},
    {"name": "Next.js", "level": 100, "category": "Frontend", "order": 5, "featured": False},
    {"name": "Bootstrap", "level": 100, "category": "Frontend", "order": 6, "featured": False},
    {"name": "Tailwind CSS", "level": 100, "category": "Frontend", "order": 7, "featured": False},
    {"name": "Vue.js", "level": 100, "category": "Frontend", "order": 8, "featured": False},
    # Backend
    {"name": "Python", "level": 100, "category": "Backend", "order": 10, "featured": True},
    {"name": "Django", "level": 100, "category": "Backend", "order": 11, "featured": True},
    {"name": "Django REST Framework", "level": 100, "category": "Backend", "order": 12, "featured": True},
    {"name": "Node.js", "level": 100, "category": "Backend", "order": 13, "featured": False},
    {"name": "Express.js", "level": 100, "category": "Backend", "order": 14, "featured": False},
    {"name": "REST APIs", "level": 100, "category": "Backend", "order": 15, "featured": False},
    {"name": "WebSockets", "level": 100, "category": "Backend", "order": 16, "featured": False},
    {"name": "C", "level": 100, "category": "Backend", "order": 17, "featured": False},
    # Database
    {"name": "PostgreSQL", "level": 100, "category": "Database", "order": 20, "featured": True},
    {"name": "MySQL", "level": 100, "category": "Database", "order": 21, "featured": False},
    {"name": "SQLite", "level": 100, "category": "Database", "order": 22, "featured": False},
    {"name": "MongoDB", "level": 100, "category": "Database", "order": 23, "featured": False},
    {"name": "SQL", "level": 100, "category": "Database", "order": 24, "featured": False},
    # Tools & DevOps
    {"name": "Git", "level": 100, "category": "Tools & DevOps", "order": 30, "featured": False},
    {"name": "GitHub", "level": 100, "category": "Tools & DevOps", "order": 31, "featured": False},
    {"name": "Docker", "level": 100, "category": "Tools & DevOps", "order": 32, "featured": False},
    {"name": "Redis", "level": 100, "category": "Tools & DevOps", "order": 33, "featured": False},
    {"name": "Celery", "level": 100, "category": "Tools & DevOps", "order": 34, "featured": False},
    {"name": "Render", "level": 100, "category": "Tools & DevOps", "order": 35, "featured": False},
    {"name": "Vercel", "level": 100, "category": "Tools & DevOps", "order": 36, "featured": False},
    {"name": "AWS EC2", "level": 100, "category": "Tools & DevOps", "order": 37, "featured": False},
    {"name": "JIRA", "level": 100, "category": "Tools & DevOps", "order": 38, "featured": False},
    {"name": "VS Code", "level": 100, "category": "Tools & DevOps", "order": 39, "featured": False},
    # AI / ML & Testing
    {"name": "NLP", "level": 100, "category": "AI / ML", "order": 40, "featured": False},
    {"name": "NLTK", "level": 100, "category": "AI / ML", "order": 41, "featured": False},
    {"name": "scikit-learn", "level": 100, "category": "AI / ML", "order": 42, "featured": False},
    {"name": "TensorFlow", "level": 100, "category": "AI / ML", "order": 43, "featured": False},
    {"name": "KNN", "level": 100, "category": "AI / ML", "order": 44, "featured": False},
    {"name": "PyTest", "level": 100, "category": "Testing & Fundamentals", "order": 50, "featured": False},
    {"name": "Unittest", "level": 100, "category": "Testing & Fundamentals", "order": 51, "featured": False},
    {"name": "DSA", "level": 100, "category": "Testing & Fundamentals", "order": 52, "featured": False},
    {"name": "DBMS", "level": 100, "category": "Testing & Fundamentals", "order": 53, "featured": False},
    {"name": "OOPS", "level": 100, "category": "Testing & Fundamentals", "order": 54, "featured": False},
]

PROJECTS = [
    {
        "title": "Woodix",
        "slug": "woodix",
        "featured": True,
        "order": 1,
        "category": "SaaS / ERP",
        "status": "Live",
        "role": "Software Developer — NayNat Technologies",
        "url": "https://www.woodix.software",
        "github_url": "",
        "technologies": "Python, Django, PostgreSQL, REST APIs, Multi-tenant Architecture, PWA",
        "description": (
            "A cloud-based, multi-tenant SaaS business management and ERP platform developed by "
            "NayNat Technologies. Built to help workshops and growing businesses run inventory, "
            "orders, GST invoices, customer records, manufacturing workflows and a connected "
            "online storefront from one reliable workspace."
        ),
        "highlights": "\n".join(
            [
                "Business, inventory, order and customer management",
                "GST-ready invoicing with CGST, SGST and IGST workflows",
                "Manufacturing workflows and bill of materials tracking",
                "Multi-tenant workspace isolation and SaaS subscription management",
                "Connected business storefront and payment workflows",
            ]
        ),
    },
    {
        "title": "Woodix AI Sales Agent",
        "slug": "woodix-ai-sales-agent",
        "featured": True,
        "order": 2,
        "category": "AI / ML",
        "status": "In Development",
        "role": "Full-Stack Developer — NayNat Technologies",
        "url": "",
        "github_url": "",
        "technologies": "Django, Django REST Framework, Vue.js, PostgreSQL, Redis, Celery, FastAPI",
        "description": (
            "An AI-powered sales automation platform built separately from the core Woodix ERP "
            "codebase and database. Designed for lead generation, qualification, product knowledge "
            "retrieval, multilingual follow-ups and demo booking workflows across Gujarati, Hindi "
            "and English."
        ),
        "highlights": "\n".join(
            [
                "Lead generation, qualification and campaign management dashboard",
                "Product knowledge base for accurate sales responses",
                "Multilingual AI conversations (Gujarati, Hindi, English)",
                "Automated sales follow-ups and demo booking workflows",
                "Call recording vault with transcripts, summaries and consent records",
            ]
        ),
    },
    {
        "title": "NayNet AI Job Portal",
        "slug": "naynet-job-portal",
        "featured": True,
        "order": 3,
        "category": "AI / ML",
        "status": "Completed",
        "role": "Co-Founder & Full-Stack Developer",
        "url": "",
        "github_url": "https://github.com/nayandobariya/NAYNET",
        "technologies": (
            "Python 3.11+, Django 4.2.27, HTML5, CSS3, JavaScript, Bootstrap, SQLite, MySQL, "
            "NLTK, scikit-learn, TensorFlow, KNN, NLP, Celery, Redis, Docker"
        ),
        "description": (
            "A full-stack Django job portal with Admin, Recruiter and Candidate roles, dashboards "
            "and workflows. Combines secure authentication, job management, resume processing and "
            "AI/ML-based candidate scoring (NLP, NLTK, scikit-learn, TensorFlow and KNN) with "
            "interview scheduling, assessments, analytics and IP audit logging."
        ),
        "highlights": "\n".join(
            [
                "Admin, Recruiter and Candidate role-based dashboards and workflows",
                "AI/ML resume analysis and candidate scoring (NLP, NLTK, scikit-learn, TensorFlow, KNN)",
                "Interview scheduling, online assessments, quizzes and admin analytics",
                "Integrated Celery, Redis, Docker and SQLite/MySQL for async processing",
                "User IP address tracking and logging for security and audit purposes",
            ]
        ),
    },
    {
        "title": "Handicraft Business Management Software",
        "slug": "handicraft-business-management-software",
        "featured": True,
        "order": 4,
        "category": "Web Applications",
        "status": "",
        "role": "Full-Stack Developer",
        "url": "",
        "github_url": "",
        "technologies": "Python, Django, SQL, HTML, CSS, JavaScript",
        "description": (
            "A business management solution tailored for handicraft businesses to handle product "
            "catalogs, customer orders, stock movement and day-to-day billing without relying on "
            "scattered spreadsheets and paper ledgers."
        ),
        "highlights": "\n".join(
            [
                "Handicraft product, inventory and stock tracking",
                "Order management and customer records",
                "Practical billing and operational reporting workflows",
            ]
        ),
    },
    {
        "title": "NayNat Tracker",
        "slug": "naynat-tracker",
        "featured": True,
        "order": 5,
        "category": "Full Stack",
        "status": "Completed",
        "role": "Full-Stack Developer",
        "url": "",
        "github_url": "https://github.com/nayandobariya/Tracker",
        "technologies": "React 19, Vite, JavaScript, Node.js, Express.js, SQLite, JWT, Bcryptjs, Google Gemini API",
        "description": (
            "A full-stack AI task and time-tracking web application with JWT authentication, "
            "bcryptjs password hashing, user-level data isolation, a persistent real-time "
            "stopwatch and 7-day productivity visualizations. Integrates Google Gemini AI for "
            "natural-language task optimization, categorization and roadmap generation."
        ),
        "highlights": "\n".join(
            [
                "JWT authentication, bcryptjs hashing and user-level data isolation",
                "Persistent real-time stopwatch with session restoration",
                "Daily productivity metrics and 7-day SVG data visualizations",
                "Google Gemini AI task optimization with rule-based offline fallback",
                "REST APIs for auth, task management, time logs and summaries",
            ]
        ),
    },
    {
        "title": "Paper Submission System",
        "slug": "paper-submission-system",
        "featured": True,
        "order": 6,
        "category": "Web Applications",
        "status": "Live",
        "role": "Python & Django Developer",
        "url": "https://pss-using-python-django-2.onrender.com",
        "github_url": "https://github.com/nayandobariya/PSS-USING-PYTHON-DJANGO",
        "technologies": "HTML, CSS, Bootstrap, JavaScript, Python, Django, SQLite3, Render, Git, GitHub, PyTest, Unittest",
        "description": (
            "A scalable Django web application for academic paper submission, approval and review "
            "workflows (also referred to as Paper Showing System). Uses asgiref async support, "
            "dynamic forms, ReportLab PDF generation, OpenPyXL Excel automation, Pillow image "
            "processing, and timezone-aware data handling."
        ),
        "highlights": "\n".join(
            [
                "Scalable Django architecture with asynchronous request handling (asgiref)",
                "Secure registration, approval workflows, file upload/download and dynamic forms",
                "PDF generation (ReportLab), Excel automation (OpenPyXL) and image processing (Pillow)",
                "Timezone-aware data handling and optimized SQL queries (pytz, sqlparse)",
            ]
        ),
    },
    {
        "title": "Resume Matcher API",
        "slug": "resume-matcher-api",
        "featured": False,
        "order": 7,
        "category": "AI / ML",
        "status": "Completed",
        "role": "Backend Developer",
        "url": "",
        "github_url": "https://github.com/nayandobariya/NAYAN-INTERVIEW-API",
        "technologies": "Python, Django, Django REST Framework, SQLite",
        "description": (
            "A backend service built with Django REST Framework as a technical assessment. Exposes "
            "clean REST API endpoints for structured resume matching and scoring logic."
        ),
        "highlights": "\n".join(
            [
                "REST API architecture built with Django REST Framework",
                "Clean endpoint structure for resume-to-role matching",
            ]
        ),
    },
    {
        "title": "Doctor Appointment Management",
        "slug": "doctor-appointment-management",
        "featured": False,
        "order": 8,
        "category": "Web Applications",
        "status": "Completed",
        "role": "Frontend & UI Developer (Group Project)",
        "url": "",
        "github_url": "https://github.com/SahilRpanjwani/doctor-appointment-management",
        "technologies": "HTML, CSS, PHP, MySQL",
        "description": (
            "A college group project for booking and managing doctor appointments. I designed and "
            "implemented the frontend and UI while teammates built the PHP/MySQL backend, QA and "
            "planning. Supports patient bookings, cancellations and doctor schedule management."
        ),
        "highlights": "\n".join(
            [
                "Patient and doctor registration interfaces",
                "Appointment booking and cancellation flow",
                "Admin panel for managing users and schedules",
                "Collaborative college group project",
            ]
        ),
    },
    {
        "title": "NayNat Technologies",
        "slug": "naynat-technologies",
        "featured": False,
        "order": 9,
        "category": "SaaS",
        "status": "Live",
        "role": "Builder — NayNat Technologies, Ahmedabad",
        "url": "https://naynat.vercel.app/",
        "github_url": "",
        "technologies": "Next.js, React.js, JavaScript, Tailwind CSS, Git, GitHub, Vercel",
        "description": (
            "Official business and technology website for NayNat Technologies in Ahmedabad. Built "
            "with reusable React/Next.js components and Tailwind CSS to showcase software services, "
            "completed and ongoing projects including Woodix (woodix.software), and contact flows."
        ),
        "highlights": "\n".join(
            [
                "Reusable responsive UI components for services, technologies, projects and contact",
                "Responsive layouts optimized for desktop, tablet and mobile devices",
                "Component-based Next.js & React architecture styled with Tailwind CSS",
                "Deployed on Vercel with interactive navigation and clean spacing",
            ]
        ),
    },
    {
        "title": "Developer Portfolio",
        "slug": "developer-portfolio",
        "featured": False,
        "order": 10,
        "category": "Full Stack",
        "status": "Live",
        "role": "Full-Stack Developer",
        "url": "https://my-portfolio7cwty.onrender.com",
        "github_url": "https://github.com/nayandobariya/my-portfolio",
        "technologies": "Python, Django, PostgreSQL, WhiteNoise, HTML, CSS, JavaScript",
        "description": (
            "This portfolio platform built with Django and PostgreSQL/SQLite. Includes a custom "
            "dark/light design system, filterable project showcase, validated contact form with "
            "honeypot spam protection, SEO sitemaps, structured data and a staff content dashboard."
        ),
        "highlights": "\n".join(
            [
                "Database-backed projects, skills, experience and notes dashboard",
                "Dark/light theme, category filtering and downloadable PDF resume",
                "WhiteNoise compressed static delivery and Render deployment config",
                "CSRF protection, POST-only admin deletes and honeypot spam guard",
            ]
        ),
    },
]

EXPERIENCES = [
    {
        "title": "Software Developer",
        "company": "i Vision Infotech · Ahmedabad, India",
        "description": (
            "Developed full-stack web applications using Python, Django, Django REST Framework "
            "(DRF) and React.js. Designed RESTful APIs, responsive interfaces and secure backend "
            "workflows; integrated Celery, Redis, WebSockets and caching for async/real-time "
            "features; deployed with AWS, Render, Git, GitHub and PyTest/Unittest; and built "
            "AI/ML resume parsing, job matching and KNN-based candidate similarity features."
        ),
        "period_label": "Dec 2025 — Mar 2026",
        "is_current": False,
        "is_education": False,
        "start_date": date(2025, 12, 1),
        "end_date": date(2026, 3, 31),
    },
    {
        "title": "Independent SaaS Product Developer",
        "company": "NayNat Technologies · Ahmedabad, India",
        "description": (
            "Designing and building Woodix and supporting AI sales automation tools — covering "
            "multi-tenant Django backends, REST APIs, database modeling, frontends and cloud "
            "deployment."
        ),
        "period_label": "Ongoing · Product Development",
        "is_current": True,
        "is_education": False,
        "start_date": None,
        "end_date": None,
    },
    {
        "title": "Freelance Full-Stack Developer",
        "company": "Independent",
        "description": (
            "Delivering practical web applications, custom business management software, Django "
            "backends, APIs and responsive user interfaces for real operational needs."
        ),
        "period_label": "Freelance Projects",
        "is_current": True,
        "is_education": False,
        "start_date": None,
        "end_date": None,
    },
    {
        "title": "Master of Computer Applications (MCA)",
        "company": "Postgraduate Degree",
        "description": (
            "Currently pursuing MCA, deepening expertise in software architecture, backend "
            "systems, databases and full-stack engineering."
        ),
        "period_label": "Currently Pursuing",
        "is_current": True,
        "is_education": True,
        "start_date": None,
        "end_date": None,
    },
    {
        "title": "Bachelor of Computer Applications (BCA)",
        "company": "Lok Jagruti Kendra University (LJKU) · Ahmedabad",
        "description": (
            "Completed BCA at Lok Jagruti Kendra University (LJKU - Ahmedabad) with a 7.50 CGPA. "
            "Built foundations in programming, DSA, DBMS, OOPS, web development and software engineering."
        ),
        "period_label": "Jul 2023 — May 2026 · CGPA 7.50",
        "is_current": False,
        "is_education": True,
        "start_date": date(2023, 7, 1),
        "end_date": date(2026, 5, 31),
    },
]

SOCIAL = [
    {"platform": "github", "username": "NayanDobariya"},
    {"platform": "linkedin", "username": "nayan-dobariya-905b82287"},
]
