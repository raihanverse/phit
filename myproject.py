class StudentDatabase:
    student_list= []
    @classmethod
    def add_student(self,student):
        self.student_list.append(student)

class Student:
    def __init__(self,student_id,name,department):
        self.student_id= student_id
        self.name= name
        self.department= department
        self.is_enrolled= False
        StudentDatabase.add_student(self)
    def get_id(self):
        return self.student_id
    def enroll_student(self):
        if self.is_enrolled:
            print(" already enrolled")
        else: 
            self.is_enrolled = True
            print(f"{self.name} successfully enrolled")
    def drop_student(self):
        if not self.is_enrolled:
            print("student has dropped out")
        else:
            print("student is still studying")
    def view_student_info(self):
            print(f"{self.student_id}, {self.name},{self.department}, {'Enrolled' if self.is_enrolled else 'Not Enrolled'}")
    
Student(101, "Raihan Ahmed", "CSE")
Student(102, "Urmi sultana", "EEE")
Student(103, "Nabil Hassan", "CIVIL")

while True:
    print("\nSTUDENT MANAGEMENT MENU")
    print("1.View all students")
    print("2.Enroll student")
    print("3. Drop student")
    print("4. Exit")
    print("------------------------------")
    option = input("choose(1-4): ")
    if option == "1":
        for x in StudentDatabase.student_list:
            x.view_student_info()
    elif option == "2":
        stdntid= input("Give student ID:")
        found = False
        for x in StudentDatabase.student_list:
            if str(x.get_id()) == stdntid:
                x.enroll_student()
                found = True
                break
        if not found:
            print("not found:")
    elif option == "3":
        stndid = input("Enter student ID: ")
        found = False
        for x in StudentDatabase.student_list:
            if str(x.get_id()) == stndid:
                x.drop_student()
                found = True
                break
        if not found:
            print("Student not found.")
    
    elif option== "4":
        print("Goodbye.")
        break
    else:
        print("Invalid choice.")