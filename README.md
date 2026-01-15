# Student Grade Management System

## Student Information
**Name:** Okeke Kizito Chibueze 
**Matric Number:** 24/15103  
**GitHub Repository:** [https://github.com/yourusername/student-grade-manager]

## Project Overview
The Student Grade Management System is a Python-based console application designed to help educators manage student information, record grades, calculate averages, and generate student reports. The system provides persistent storage using JSON files and includes features for adding, viewing, updating, and deleting student records.

---

## Complete Software Development Life Cycle (SDLC)

### Phase 1: Planning and Requirements Analysis

#### 1.1 Project Objectives
- Develop a simple, user-friendly grade management system
- Enable efficient storage and retrieval of student data
- Provide grade calculation and reporting capabilities
- Ensure data persistence across sessions

#### 1.2 Functional Requirements
- **FR1:** System shall allow adding new students with unique IDs
- **FR2:** System shall allow adding grades for specific subjects
- **FR3:** System shall calculate average grades automatically
- **FR4:** System shall convert numerical scores to letter grades (A-F)
- **FR5:** System shall display individual student reports
- **FR6:** System shall list all students with their averages
- **FR7:** System shall allow deletion of student records
- **FR8:** System shall persist data in JSON format

#### 1.3 Non-Functional Requirements
- **NFR1:** System must be responsive with minimal latency
- **NFR2:** Data must be stored persistently in JSON format
- **NFR3:** User interface must be intuitive and easy to navigate
- **NFR4:** Input validation must prevent invalid data entry
- **NFR5:** Code must be well-documented and maintainable

#### 1.4 Stakeholders
- Primary Users: Teachers, Educational Administrators
- Secondary Users: Academic Coordinators
- Development Team: Solo Developer

---

### Phase 2: System Design

#### 2.1 Architecture Design
**Architecture Pattern:** Model-View-Controller (MVC) adapted for console application
- **Model:** `StudentGradeManager` class (data management)
- **View:** Console interface functions (`display_menu`, `display_student_report`)
- **Controller:** `main()` function (user input handling)

#### 2.2 Class Design

**Class: StudentGradeManager**

Attributes:
- `data_file` (string): Path to JSON storage file
- `students` (dictionary): In-memory student data structure

Methods:
- `__init__(data_file)`: Initialize manager with data file
- `load_students()`: Load student data from JSON file
- `save_students()`: Save student data to JSON file
- `add_student(student_id, name, course)`: Add new student
- `add_grade(student_id, subject, score)`: Add grade for subject
- `calculate_average(student_id)`: Calculate student's average grade
- `get_letter_grade(score)`: Convert numerical to letter grade
- `display_student_report(student_id)`: Show complete student report
- `list_all_students()`: Display all students summary
- `delete_student(student_id)`: Remove student from system

#### 2.3 Data Structure Design

**Student Record Format (JSON):**
```json
{
  "student_id": {
    "name": "Student Name",
    "course": "Course Name",
    "grades": {
      "subject1": score1,
      "subject2": score2
    },
    "date_added": "YYYY-MM-DD HH:MM:SS"
  }
}
```

#### 2.4 User Interface Design

**Main Menu Structure:**
```
1. Add New Student
2. Add Grade
3. View Student Report
4. List All Students
5. Delete Student
6. Exit
```

#### 2.5 Algorithm Design

**Grade Letter Conversion Algorithm:**
- Score >= 90: Grade A
- Score >= 80: Grade B
- Score >= 70: Grade C
- Score >= 60: Grade D
- Score < 60: Grade F

**Average Calculation Algorithm:**
- Sum all subject scores
- Divide by number of subjects
- Return average (0 if no grades)

---

### Phase 3: Implementation

#### 3.1 Technology Stack
- **Programming Language:** Python 3.x
- **Data Storage:** JSON (using built-in `json` module)
- **File I/O:** Built-in `os` module
- **Date/Time:** Built-in `datetime` module

#### 3.2 Coding Standards
- PEP 8 compliance for Python code style
- Descriptive variable and function names matching design
- Comprehensive docstrings for all classes and methods
- Error handling for file operations and user input
- Input validation for all user entries

#### 3.3 Implementation Highlights

**Data Persistence Implementation:**
- JSON file (`students_data.json`) stores all student records
- Automatic save after each data modification
- Graceful handling of missing or corrupted data files

**Error Handling:**
- Duplicate student ID prevention
- Invalid score range validation (0-100)
- Student not found error messages
- JSON parsing error recovery

**User Input Validation:**
- Numeric validation for scores
- Confirmation prompts for deletions
- Trimmed input to prevent whitespace issues

---

### Phase 4: Testing

#### 4.1 Unit Testing Plan

**Test Case 1: Add Student**
- **Input:** student_id="S001", name="John Doe", course="Computer Science"
- **Expected Output:** Student added successfully, data saved to JSON
- **Status:** Pass

**Test Case 2: Add Duplicate Student**
- **Input:** student_id="S001" (already exists)
- **Expected Output:** Error message about duplicate ID
- **Status:** Pass

**Test Case 3: Add Valid Grade**
- **Input:** student_id="S001", subject="Mathematics", score=85
- **Expected Output:** Grade added and saved
- **Status:** Pass

**Test Case 4: Add Invalid Grade**
- **Input:** student_id="S001", subject="Physics", score=105
- **Expected Output:** Error message about invalid score range
- **Status:** Pass

**Test Case 5: Calculate Average**
- **Input:** student_id="S001" with grades: Math=85, Physics=90, Chemistry=88
- **Expected Output:** Average = 87.67
- **Status:** Pass

**Test Case 6: Letter Grade Conversion**
- **Input:** score=92
- **Expected Output:** Letter grade "A"
- **Status:** Pass

**Test Case 7: Display Student Report**
- **Input:** student_id="S001"
- **Expected Output:** Formatted report with all grades and average
- **Status:** Pass

**Test Case 8: Delete Student**
- **Input:** student_id="S001", confirmation="yes"
- **Expected Output:** Student deleted, data updated in JSON
- **Status:** Pass

#### 4.2 Integration Testing
- Test data persistence across application restarts
- Verify JSON file integrity after multiple operations
- Test edge cases (empty database, single student, many students)

#### 4.3 User Acceptance Testing
- Verify menu navigation is intuitive
- Confirm error messages are clear and helpful
- Validate report formatting is readable
- Test complete user workflows

---

### Phase 5: Deployment

#### 5.1 Deployment Environment
- **Platform:** Cross-platform (Windows, macOS, Linux)
- **Requirements:** Python 3.6 or higher
- **Storage:** Local file system

#### 5.2 Installation Instructions
1. Ensure Python 3.6+ is installed
2. Clone the repository
3. Navigate to project directory
4. Run: `python grade_manager.py`

#### 5.3 Configuration
- Data file location: `students_data.json` (created automatically)
- No additional configuration required

---

### Phase 6: Maintenance

#### 6.1 Maintenance Activities
- **Corrective Maintenance:** Bug fixes based on user feedback
- **Adaptive Maintenance:** Updates for new Python versions
- **Perfective Maintenance:** Performance optimization
- **Preventive Maintenance:** Code refactoring and documentation updates

#### 6.2 Future Enhancements
- Add search functionality by student name
- Implement grade statistics (class average, highest/lowest)
- Add export to CSV/Excel functionality
- Create GUI version using tkinter
- Add user authentication and authorization
- Implement grade history tracking
- Add support for multiple semesters/terms

#### 6.3 Known Limitations
- Single-user system (no concurrent access)
- No database backend (JSON file storage only)
- Limited to console interface
- No built-in backup mechanism

---

## How to Use

### Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/student-grade-manager.git
   cd student-grade-manager
   ```

2. Run the application:
   ```bash
   python grade_manager.py
   ```

### Usage Examples

**Adding a New Student:**
1. Select option 1 from menu
2. Enter Student ID (e.g., "S001")
3. Enter Student Name (e.g., "John Doe")
4. Enter Course (e.g., "Computer Science")

**Adding Grades:**
1. Select option 2 from menu
2. Enter Student ID
3. Enter Subject name
4. Enter Score (0-100)

**Viewing Reports:**
1. Select option 3 from menu
2. Enter Student ID to view complete report

**Listing All Students:**
1. Select option 4 to see summary of all students

**Deleting a Student:**
1. Select option 5
2. Enter Student ID
3. Confirm deletion

---

## Project Structure
```
student-grade-manager/
│
├── grade_manager.py          # Main application file
├── students_data.json         # Auto-generated data file
└── README.md                  # This file
```

---

## Grading System
- **A:** 90-100
- **B:** 80-89
- **C:** 70-79
- **D:** 60-69
- **F:** Below 60

---

## Technical Documentation

### Dependencies
- Python 3.6+
- Built-in modules only (json, os, datetime)

### Data Storage Format
Student data is stored in JSON format with the following structure:
- Student ID (key)
- Name, Course, Date Added
- Grades dictionary (subject: score pairs)

### Error Handling
The system includes comprehensive error handling for:
- File I/O operations
- Invalid user input
- Duplicate entries
- Missing records
- JSON parsing errors

---

## License
This project is created for educational purposes.

---

## Contact
For questions or feedback, please contact through GitHub.

---

**Project Completion Date:** January 2026  
**SDLC Methodology:** Traditional Waterfall Model  
**Development Duration:** Planning to Deployment
