ABOUT = {
    "title": "Software Developer | Full-Stack Developer | SaaS Builder",
    "description": (
        "I build web applications, backend systems and SaaS products that solve real-world "
        "business problems — inventory, invoices, orders, manufacturing workflows, and the "
        "operational details that spreadsheets stop handling well.\n\n"
        "Most of my recent work goes into Woodix, a cloud-based, multi-tenant SaaS ERP "
        "platform developed by NayNat Technologies in Ahmedabad. Alongside that, I work on "
        "AI-assisted tools, freelance full-stack projects, Django REST APIs, and modern React "
        "and web interfaces.\n\n"
        "I have completed a Bachelor of Computer Applications (BCA) and I am currently pursuing "
        "a Master of Computer Applications (MCA). I care about shipping clean, maintainable "
        "software that people can actually run in production."
    ),
}

# `level` is stored purely to keep backward compatibility with the existing schema.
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
    # Database
    {"name": "MySQL", "level": 100, "category": "Database", "order": 20, "featured": False},
    {"name": "PostgreSQL", "level": 100, "category": "Database", "order": 21, "featured": True},
    {"name": "SQLite", "level": 100, "category": "Database", "order": 22, "featured": False},
    {"name": "MongoDB", "level": 100, "category": "Database", "order": 23, "featured": False},
    # Tools & DevOps
    {"name": "Git", "level": 100, "category": "Tools & DevOps", "order": 30, "featured": False},
    {"name": "GitHub", "level": 100, "category": "Tools & DevOps", "order": 31, "featured": False},
    {"name": "Docker", "level": 100, "category": "Tools & DevOps", "order": 32, "featured": False},
    {"name": "Redis", "level": 100, "category": "Tools & DevOps", "order": 33, "featured": False},
    {"name": "Celery", "level": 100, "category": "Tools & DevOps", "order": 34, "featured": False},
    {"name": "Render", "level": 100, "category": "Tools & DevOps", "order": 35, "featured": False},
    {"name": "Vercel", "level": 100, "category": "Tools & DevOps", "order": 36, "featured": False},
    {"name": "AWS EC2", "level": 100, "category": "Tools & DevOps", "order": 37, "featured": False},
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
        "technologies": "Python, Django, HTML, CSS, AI/ML",
        "description": (
            "A Django-based job portal combining standard recruitment workflows with AI-assisted "
            "candidate matching. Supports candidate and recruiter flows, job applications, resume "
            "analysis and relevant job recommendations."
        ),
        "highlights": "\n".join(
            [
                "Separate candidate and recruiter workflows",
                "Job posting, discovery and application tracking",
                "Resume analysis and skill-based job recommendations",
                "AI-assisted recruitment pipeline built on Django",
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
        "technologies": "React 19, Vite, Node.js, Express, SQLite, JWT, Google Gemini API",
        "description": (
            "A full-stack task and time-tracking web application with JWT authentication, per-user "
            "data isolation, a persistent real-time stopwatch and a 7-day SVG productivity chart. "
            "Tasks can be drafted in plain language and optimized using Google Gemini (gemini-1.5-flash), "
            "with a local rule-based fallback when offline."
        ),
        "highlights": "\n".join(
            [
                "Signup, login and JWT-protected REST API routes",
                "Persistent real-time stopwatch with session recovery",
                "Daily productivity summary and 7-day activity chart",
                "Optional Gemini task optimizer with rule-based offline fallback",
            ]
        ),
    },
    {
        "title": "Paper Submission System",
        "slug": "paper-submission-system",
        "featured": True,
        "order": 6,
        "category": "Web Applications",
        "status": "Completed",
        "role": "Python & Django Developer",
        "url": "",
        "github_url": "https://github.com/nayandobariya/PSS-USING-PYTHON-DJANGO",
        "technologies": "Python, Django, SQLite, Pillow, ReportLab, openpyxl",
        "description": (
            "A Django web application built for academic paper submission and examination workflows. "
            "Handles student and teacher registration, admin approvals, paper uploads and reviews, "
            "online exams, and automated PDF/Excel exports."
        ),
        "highlights": "\n".join(
            [
                "Registration and approval flows for students and faculty",
                "Paper upload, review and controlled download module",
                "Built-in online examination module",
                "Automated PDF (ReportLab) and Excel (openpyxl) reports",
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
        "url": "https://naynat.vercel.app",
        "github_url": "",
        "technologies": "Web Development, SaaS Architecture, Product Engineering",
        "description": (
            "Company website and product engineering practice based in Ahmedabad, Gujarat. "
            "Behind the Woodix multi-tenant SaaS ERP platform (woodix.software) and supporting "
            "AI sales automation software for growing teams."
        ),
        "highlights": "\n".join(
            [
                "Official website for NayNat Technologies",
                "Home of the Woodix multi-tenant SaaS ERP platform",
                "Focused on practical business software and product delivery",
            ]
        ),
    },
    {
        "title": "Developer Portfolio",
        "slug": "developer-portfolio",
        "featured": False,
        "order": 10,
        "category": "Full Stack",
        "status": "Completed",
        "role": "Full-Stack Developer",
        "url": "",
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
                "Dark/light theme, category filtering and print-ready PDF resume",
                "WhiteNoise compressed static delivery and Render deployment config",
                "CSRF protection, POST-only admin deletes and honeypot spam guard",
            ]
        ),
    },
]

EXPERIENCES = [
    {
        "title": "Independent SaaS Product Developer",
        "company": "NayNat Technologies",
        "description": (
            "Designing and building Woodix and supporting AI sales automation tools from "
            "Ahmedabad — covering multi-tenant Django backends, REST APIs, database modeling, "
            "frontends and cloud deployment."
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
        "title": "Software Development Intern",
        "company": "Software Development Internship",
        "description": (
            "Hands-on software development internship focused on real-world application "
            "building, debugging, backend logic and collaborative development workflows."
        ),
        "period_label": "Internship",
        "is_current": False,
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
        "company": "Undergraduate Degree",
        "description": (
            "Completed BCA with a strong foundation in programming, web development, database "
            "management and software engineering principles."
        ),
        "period_label": "Completed",
        "is_current": False,
        "is_education": True,
        "start_date": None,
        "end_date": None,
    },
]

SOCIAL = [
    {"platform": "github", "username": "NayanDobariya"},
    {"platform": "linkedin", "username": "nayan-dobariya-905b82287"},
]
