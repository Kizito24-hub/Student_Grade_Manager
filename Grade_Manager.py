#!/usr/bin/env python3
"""
Student Grade Management System
A simple application to manage student grades and calculate statistics
"""

import json
import os
from datetime import datetime


class StudentGradeManager:
    """Main class to manage student grades"""
    
    def __init__(self, data_file="students_data.json"):
        """Initialize the grade manager with a data file"""
        self.data_file = data_file
        self.students = self.load_students()
    
    def load_students(self):
        """Load student data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as file:
                    return json.load(file)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def save_students(self):
        """Save student data to JSON file"""
        with open(self.data_file, 'w') as file:
            json.dump(self.students, file, indent=4)
    
    def add_student(self, student_id, name, course):
        """Add a new student to the system"""
        if student_id in self.students:
            print(f"Error: Student with ID {student_id} already exists!")
            return False
        
        self.students[student_id] = {
            "name": name,
            "course": course,
            "grades": {},
            "date_added": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.save_students()
        print(f"Student {name} (ID: {student_id}) added successfully!")
        return True
    
    def add_grade(self, student_id, subject, score):
        """Add a grade for a specific subject"""
        if student_id not in self.students:
            print(f"Error: Student with ID {student_id} not found!")
            return False
        
        if not (0 <= score <= 100):
            print("Error: Score must be between 0 and 100!")
            return False
        
        self.students[student_id]["grades"][subject] = score
        self.save_students()
        print(f"Grade added: {subject} = {score}")
        return True
    
    def calculate_average(self, student_id):
        """Calculate average grade for a student"""
        if student_id not in self.students:
            return None
        
        grades = self.students[student_id]["grades"]
        if not grades:
            return 0
        
        return sum(grades.values()) / len(grades)
    
    def get_letter_grade(self, score):
        """Convert numerical score to letter grade"""
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
    
    def display_student_report(self, student_id):
        """Display complete report for a student"""
        if student_id not in self.students:
            print(f"Error: Student with ID {student_id} not found!")
            return
        
        student = self.students[student_id]
        print("\n" + "="*50)
        print(f"STUDENT REPORT")
        print("="*50)
        print(f"ID: {student_id}")
        print(f"Name: {student['name']}")
        print(f"Course: {student['course']}")
        print(f"Date Added: {student['date_added']}")
        print("\nGrades:")
        print("-"*50)
        
        if not student['grades']:
            print("No grades recorded yet.")
        else:
            for subject, score in student['grades'].items():
                letter = self.get_letter_grade(score)
                print(f"  {subject}: {score} ({letter})")
            
            avg = self.calculate_average(student_id)
            avg_letter = self.get_letter_grade(avg)
            print("-"*50)
            print(f"Average: {avg:.2f} ({avg_letter})")
        print("="*50 + "\n")
    
    def list_all_students(self):
        """List all students in the system"""
        if not self.students:
            print("No students in the system.")
            return
        
        print("\n" + "="*50)
        print("ALL STUDENTS")
        print("="*50)
        for student_id, data in self.students.items():
            avg = self.calculate_average(student_id)
            print(f"ID: {student_id} | Name: {data['name']} | Course: {data['course']} | Avg: {avg:.2f}")
        print("="*50 + "\n")
    
    def delete_student(self, student_id):
        """Remove a student from the system"""
        if student_id not in self.students:
            print(f"Error: Student with ID {student_id} not found!")
            return False
        
        del self.students[student_id]
        self.save_students()
        print(f"Student {student_id} deleted successfully!")
        return True


def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("STUDENT GRADE MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add New Student")
    print("2. Add Grade")
    print("3. View Student Report")
    print("4. List All Students")
    print("5. Delete Student")
    print("6. Exit")
    print("="*50)


def main():
    """Main function to run the application"""
    manager = StudentGradeManager()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == "1":
            student_id = input("Enter Student ID: ").strip()
            name = input("Enter Student Name: ").strip()
            course = input("Enter Course: ").strip()
            manager.add_student(student_id, name, course)
        
        elif choice == "2":
            student_id = input("Enter Student ID: ").strip()
            subject = input("Enter Subject: ").strip()
            try:
                score = float(input("Enter Score (0-100): ").strip())
                manager.add_grade(student_id, subject, score)
            except ValueError:
                print("Error: Invalid score!")
        
        elif choice == "3":
            student_id = input("Enter Student ID: ").strip()
            manager.display_student_report(student_id)
        
        elif choice == "4":
            manager.list_all_students()
        
        elif choice == "5":
            student_id = input("Enter Student ID to delete: ").strip()
            confirm = input(f"Are you sure you want to delete student {student_id}? (yes/no): ").strip().lower()
            if confirm == "yes":
                manager.delete_student(student_id)
        
        elif choice == "6":
            print("\nThank you for using Student Grade Management System!")
            break
        
        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
