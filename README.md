I have developed a Student Management System using Python, SQLite, and CSV.

I want you to transform my existing project into a professional, clean, maintainable, and industry-standard application suitable for a CSE student's portfolio, resume, GitHub, and technical interviews.

**IMPORTANT:**
Do not create a completely new project immediately. First, carefully analyze my existing source code and project structure. Understand the current implementation before making changes.

### 1. Existing Project Features

Preserve all these existing features:

1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Student Performance Report
7. Topper Details
8. Class Performance
9. Export Student Details to CSV
10. Import Students from CSV
11. Exit

### 2. Code Quality Improvements

Improve the code using professional Python development practices:

- Follow PEP 8 coding standards.
- Use meaningful variable and function names.
- Organize code into reusable functions.
- Avoid duplicate code.
- Use proper exception handling.
- Add meaningful comments and docstrings.
- Implement input validation.
- Handle database errors safely.
- Use parameterized SQL queries.
- Separate business logic from user interface.
- Make the code readable and maintainable.

### 3. Database Improvements

- Use SQLite properly.
- Implement a clean database connection structure.
- Add appropriate constraints.
- Prevent duplicate student roll numbers.
- Handle database errors.
- Ensure data is stored permanently.
- Use transactions where appropriate.

### 4. Student Management Improvements

- Validate student names and marks.
- Marks must be between 0 and 100.
- Display grades automatically.
- Display meaningful messages for successful and unsuccessful operations.
- Handle empty database situations.
- Handle invalid user inputs without crashing.

### 5. CSV Improvements

- Export student details with headers.
- Include calculated grades.
- Import student records safely.
- Skip duplicate records.
- Validate imported data.
- Handle missing or incorrect CSV files.
- Display an import summary.

### 6. User Interface Improvements

Keep the application beginner-friendly but professional.

- Create a clean menu interface.
- Use consistent formatting.
- Display student records in a readable table.
- Show clear success and error messages.
- Add confirmation before deleting records.
- Make navigation simple.

### 7. Project Architecture

Organize the project into a professional structure, such as:

student_management_system/
│
├── main.py
├── database.py
├── student.py
├── reports.py
├── csv_handler.py
├── requirements.txt
├── README.md
├── .gitignore
├── tests/
│   └── test_student.py
└── data/
    └── students.db

You may improve this structure if a better architecture is appropriate.

### 8. Testing

Add tests for:

- Adding students.
- Duplicate roll numbers.
- Searching students.
- Updating student records.
- Deleting students.
- Invalid marks.
- Grade calculation.
- CSV import and export.
- Empty database handling.

Use Python's unittest or pytest.

### 9. GitHub Documentation

Create a professional README.md containing:

- Project title.
- Project overview.
- Features.
- Technologies used.
- Project folder structure.
- Installation instructions.
- How to run the project.
- Example outputs.
- Screenshots section.
- Future enhancements.

### 10. Professional Standards

Make the project look like a real software development project.

Focus on:
- Clean architecture.
- Code reusability.
- Maintainability.
- Reliability.
- Error handling.
- Testing.
- Documentation.

Do not add unnecessary advanced technologies just to make the project look complicated.

### 11. Important Instructions for Copilot

Work step by step.

1. First analyze my complete existing project.
2. Identify bugs, weaknesses, and improvement opportunities.
3. Explain the proposed changes.
4. Show the improved folder structure.
5. Refactor the existing code carefully.
6. Preserve all 11 existing features.
7. Explain each important change in simple English.
8. Give me the exact commands to run the project.
9. Test the application and fix errors.
10. Do not move to the next major stage until I approve the current stage.

I am a beginner Python developer, so explain technical concepts clearly.

**Final Goal:**

Deliver a professional, reliable, well-documented Student Management System that I can confidently upload to GitHub, add to my resume, demonstrate in college, and explain during technical interviews.
