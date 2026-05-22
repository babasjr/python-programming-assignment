# Student Grade System (GPA Calculator)

def get_grade_point(score):
    """Convert score to grade point"""
    if 70 <= score <= 100:
        return 5, 'A'
    elif 60 <= score <= 69:
        return 4, 'B'
    elif 50 <= score <= 59:
        return 3, 'C'
    elif 45 <= score <= 49:
        return 2, 'D'
    elif 40 <= score <= 44:
        return 1, 'E'
    else:
        return 0, 'F'

def main():
    print("=== Student Grade System (GPA Calculator) ===")
    
    total_points = 0
    total_credits = 0
    courses = []
    
    while True:
        course = input("\nEnter course name (or 'done' to finish): ").strip()
        if course.lower() == 'done':
            break
        
        try:
            score = float(input("Enter score (0-100): "))
            credit = int(input("Enter credit unit: "))
            
            if not (0 <= score <= 100):
                print("Score must be between 0 and 100!")
                continue
            
            point, grade = get_grade_point(score)
            total_points += point * credit
            total_credits += credit
            
            print(f"Grade: {grade} (Grade Point: {point})")
            courses.append((course, score, credit, grade))
        except ValueError:
            print("Invalid input! Please enter numbers.")
    
    if total_credits > 0:
        gpa = total_points / total_credits
        print("\n=== Results ===")
        for course, score, credit, grade in courses:
            print(f"Course: {course} | Score: {score} | Credit: {credit} | Grade: {grade}")
        print(f"\nFinal GPA = {gpa:.2f}")
    else:
        print("No courses entered.")

if __name__ == "__main__":
    main()
