from functools import reduce 

class Student: 
    students_list = []  # Class variable to store all students
    
    def __init__(self, name, age, *scores): 
        self.name = name
        self.age = age 
        self.scores = scores 
        Student.students_list.append(self)
    
    def get_average(self): 
        if not self.scores:  # Handle case with no scores
            return 0
        return sum(self.scores) / len(self.scores) 
    
    @staticmethod 
    def filter_passing_students(passing_score=50): 
        """Filter students who have average score >= passing_score"""
        return list(filter(lambda s: s.get_average() >= passing_score, Student.students_list)) 
    
    @staticmethod 
    def get_highest_score(): 
        """Get student with highest average score"""
        if not Student.students_list:
            return None
        return reduce(lambda x, y: x if x.get_average() > y.get_average() else y, Student.students_list) 
    
    @staticmethod 
    def display_students(): 
        """Display all students with their details"""
        if not Student.students_list:
            print("No students in the system.")
            return
            
        print("\nAll Students:")
        print("-" * 40)
        for student in Student.students_list: 
            print(f"Name: {student.name}, Age: {student.age}, Avg Score: {student.get_average():.2f}")
    
    @staticmethod
    def get_class_average():
        """Calculate average score of all students"""
        if not Student.students_list:
            return 0
        total_avg = sum(student.get_average() for student in Student.students_list)
        return total_avg / len(Student.students_list)
    
    @staticmethod
    def clear_all_students():
        """Clear all student records"""
        Student.students_list.clear()
        print("All student records cleared.")

# Demonstration
def main():
    # Adding Student Records 
    s1 = Student("Alice", 20, 45, 78, 90) 
    s2 = Student("Bob", 21, 88, 92, 85) 
    s3 = Student("Charlie", 22, 40, 35, 30)
    s4 = Student("Diana", 19, 95, 98, 92)

    # Display Students 
    Student.display_students() 
    
    # Filter Passing Students 
    passing_students = Student.filter_passing_students() 
    print("\nPassing Students (Score >= 50):")
    print("-" * 30)
    for student in passing_students: 
        print(f"{student.name} - Average: {student.get_average():.2f}")
    
    # Find Student with Highest Score 
    top_student = Student.get_highest_score() 
    print(f"\nTop Student: {top_student.name} with Avg Score: {top_student.get_average():.2f}")
    
    # Class Statistics
    print(f"\nClass Average Score: {Student.get_class_average():.2f}")
    print(f"Total Students: {len(Student.students_list)}")
    print(f"Passing Students: {len(passing_students)}")

if __name__ == "__main__":
    main()