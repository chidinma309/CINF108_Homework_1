"""
course_rules.py

This module prints the grading and assignment submission rules
for the class, as outlined in the course syllabus.
"""

def print_learning_objectives():
    print("=== Course Learning Objectives ===")
    print("Upon completion of this course, students should be able to:")
    print("• Understand basic programming concepts and fundamentals [SLO 1.1]")
    print("• Gain the background needed to design, develop, and implement simple computer programs [SLO 1.1, 1.3]")
    print("• Learn basic programming in Python or expand technical knowledge using Python 3 [SLO 2.3]")
    print("• Practice programming to solve real-world problems [SLO 1.1, 1.3, 2.1, 2.3]")
    print("• Develop time-management skills through self-scheduling and discipline in an unstructured environment.\n")


def print_grading_rules():
    print("=== Deliverables and Grading Criteria ===")
    print("Grading is based on the following criteria:")
    print("1. Submitted on time.")
    print("   - Any assignment marked as late in Brightspace will receive 0 points.")
    print("   - Example: If the deadline is 11:59PM and your submission is timestamped 11:59:01, it is late.")
    print("   - No exceptions. Plan accordingly.")
    print("2. Quality.")
    print("   - The instructor will run your code. If your code does not execute successfully, points will be deducted.")
    print("3. Content.")
    print("   - Read assignments carefully and ensure all requirements are met. Incomplete submissions lose points.")
    print("4. Repository Access.")
    print("   - Your code repository must be publicly accessible (e.g., GitHub).")
    print("   - If using another platform, ensure files are downloadable.")
    print("5. Screenshots.")
    print("   - Some assignments require a screenshot of your program’s results (.jpeg). Include as instructed.")
    print("6. All grades are individual.\n")


def print_missed_work_policy():
    print("=== Missed Exams and Assignments Policy ===")
    print("• There are no make-up opportunities for missed assignments, quizzes, or exams.")
    print("• Exceptions are made only for religious observance or medical absences with a doctor’s note.")
    print("• Late submissions receive 0 points.")
    print("• Refer to the University’s Medical Excuse Policy for more details.\n")


def print_course_rules():
    """Prints all course rules and grading policies."""
    print_learning_objectives()
    print_grading_rules()
    print_missed_work_policy()


if __name__ == "__main__":
    print_course_rules()
