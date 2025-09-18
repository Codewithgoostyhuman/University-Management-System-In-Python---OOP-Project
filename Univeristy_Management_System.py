#this is a university management system
#this is the main file where everything will execute
import os
from string import whitespace 

#THIS FUNCTION WILL BE USED TO VALIDATE INTEGERS
def validateInteger(string):
    while True:
        try:
            integer = int(input(f"Enter {string}: "))
            return integer
        except ValueError:
            print("Enter a valid integer")
    
    


#this is the parent class , all other classes will inherit from it
class universitymember:
    #this a variable to keep track of the number of univeristy members
    numberOfMembers = 0
    #this is the constructor
    def __init__(self,name = "",age = 0,gender = ""):
        self.__name = name
        self.__age = age
        self.__gender = gender
        universitymember.numberOfMembers += 1
    
    #these are getters and setters for name
    @property
    def name(self):
        return self.__name
    @name.setter
    def name(self,name):
        self.__name = name

    #these are getter and setters for age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self , age):
        self.__age = age
    #these are getters and setters fro gender
    @property
    def gender(self):
        return self.__gender
    @gender.setter
    def gender(self,gender):
       self.__gender = gender
    
    #these functions are to take input from user in name , age and gender - these are also getters and setters
    def setname(self):
        while True:
            self.__name = input("Enter name: ")
            if not self.__name.replace(" ","").isalpha():
                continue
            return
    def setage(self):
        while True:
            self.__age = validateInteger("age")
            if self.__age <= 0 or self.__age >= 150:
                print("Age can not be less than 0 or greater than 150: ")
                continue
            break              
    def setgender(self):
        while True:
            self.__gender = input("Enter gender ( Male , Female or Other ): ")
            if self.__gender not in ["Male","male","Female","female","Other","other"]:
                print("Enter a valid gender ( Male , Female or Other ): ")
            else:
                if self.__gender in ["Other","other"]:
                    self.__gender = input("Specify your gender: ")
                    break
                else:
                    break
    def printDetails(self):
        print(f"Name: {self.__name}\nAge: {self.__age}\nGender: {self.__gender}")

#this is the student class , derived from universitymember class
class student(universitymember):
    #this class variable will keep track of the number of students
    numberOfStudents = 0
    def __init__(self,name = "" , age = "",gender = "",studentId = "", CGPA = 0.0):
        #this calls the constructor of the parent class
        super().__init__(name,age,gender)
        #here i initialize the variables of student class
        self.__studentId = studentId
        self.__CGPA = CGPA
        student.numberOfStudents += 1
    @property
    def studentId(self):
        return self.__studentId
    @studentId.setter
    def studentId(self , studentId):
        self.__studentId =  studentId
    def setStudentId(self):
        
        while True:
            self.__studentId = input("Enter your studentId (e.g F2024376279, S2024376279): ")
            if os.path.exists(f"{self.__studentId}.txt"):
                print("Student Id exists")
                continue
            if len(self.studentId) != 11 or self.__studentId[0].upper() not in ["F","S"] or not self.__studentId[1:].isdigit():
                print("Enter a valid student Id")
                continue
            if os.path.exists(f"{self.__studentId}.txt"):
                print("This StudentId already exists. Try again.")
                continue
            break
        return self.studentId
    
    @property
    def CGPA(self):
        return self.__CGPA
    @CGPA.setter
    def CGPA(self,cgpa):
        self.__CGPA = cgpa
    def setCGPA(self):
        while True:
            try:
                self.__CGPA = float(input("Enter CGPA: "))
                if self.__CGPA < 0 or self.CGPA > 4.0:
                    print("Invalid CGPA!")
                    continue
                break
            except ValueError:
                print("Enter a valid integer: ")
    def printDetails(self):
        super().printDetails()
        print(f"Student Id: {self.__studentId}\nCGPA: {self.__CGPA}")


#this is the under-graduate students class , it is derived from student and is grandchild of universitymember class
class undergraduate(student):
    #this class variable will keep track of the number of undergraduate students
    numberOfUnderGraduates = 0
    def __init__(self,name = "",age = "",gender = "",studentId = "",cgpa = 0.0 , semester = 0 , department = "" , program = ""):
        #this calls the constructor of the student class
        super().__init__(name,age,gender,studentId,cgpa)
        self.__semester = semester
        self.__department = department
        self.__program = program
        undergraduate.numberOfUnderGraduates += 1
    @property
    def semester(self):
        return self.__semester
    @semester.setter
    def semester(self,semester):
        self.__semester = semester
    def setSemester(self):
        while True:
            try:
                self.__semester = int(input("Enter semester: "))
                if self.__semester < 1 or self.__semester > 8:
                    print("Invalid semester number!")
                    continue
                break
            except ValueError:
                print("Enter a valid integer")
    @property
    def department(self):
        return self.__department
    @department.setter
    def department(self,department):
        self.__department = department
    def setDepartment(self):
        departments = [
    "Department of Computer Science",
    "Department of Software Engineering",
    "Department of Artificial Intelligence",
    "Department of Data Science",
    "Department of Cyber Security",
    "Department of Information Technology",
    "Department of Electrical Engineering",
    "Department of Mechanical Engineering",
    "Department of Civil Engineering",
    "Department of Biotechnology",
    "Department of Chemistry",
    "Department of Physics",
    "Department of Mathematics",
    "Department of Psychology",
    "Department of Business Administration",
    "Department of Economics",
    "Department of English",
    "Department of Media and Communication",
    "Department of International Relations",
    "Department of Political Science"
    ]
        while True:
            print("Available Departments: ")
            for d in departments:
                print(" -",d)
            self.__department = input("Enter department from the list above(case-sensitive): ")
            if not self.__department in departments:
                print("Choose department fromt the list")
                continue
            break


    @property
    def program(self):
        return self.__program
    @program.setter
    def program(self,program):
        self.__program = program
    def setProgram(self):
        # Programs offered by each department (all 8-semester undergrad)
        programs_by_department = {
    "Department of Computer Science": [
        "BS Computer Science"
    ],
    "Department of Software Engineering": [
        "BS Software Engineering"
    ],
    "Department of Artificial Intelligence": [
        "BS Artificial Intelligence"
    ],
    "Department of Data Science": [
        "BS Data Science"
    ],
    "Department of Cyber Security": [
        "BS Cyber Security"
    ],
    "Department of Information Technology": [
        "BS Information Technology"
    ],
    "Department of Electrical Engineering": [
        "BS Electrical Engineering"
    ],
    "Department of Mechanical Engineering": [
        "BS Mechanical Engineering"
    ],
    "Department of Civil Engineering": [
        "BS Civil Engineering"
    ],
    "Department of Biotechnology": [
        "BS Biotechnology"
    ],
    "Department of Chemistry": [
        "BS Chemistry"
    ],
    "Department of Physics": [
        "BS Physics"
    ],
    "Department of Mathematics": [
        "BS Mathematics"
    ],
    "Department of Psychology": [
        "BS Psychology"
    ],
    "Department of Business Administration": [
        "BBA (Bachelor of Business Administration)"
    ],
    "Department of Economics": [
        "BS Economics"
    ],
    "Department of English": [
        "BS English Literature"
    ],
    "Department of Media and Communication": [
        "BS Media and Communication"
    ],
    "Department of International Relations": [
        "BS International Relations"
    ],
    "Department of Political Science": [
        "BS Political Science"
    ]
}


        while True:
            print("Available Programs in ",self.__department)
            for p in programs_by_department[self.__department]:
                print(' -',p)
            self.__program = input(f"Enter program from the list above: ")
            if not self.__program in programs_by_department[self.__department]:
                print("Enter a valid program!")
                continue
            break

    def printDetails(self):
        super().printDetails()
        print(f"Department: {self.__department}\nProgram: {self.__program}\nSemester: {self.__semester}")

    def writedetailstofile(self):
        with open(f"{self.studentId}.txt","w") as ug:
            ug.write(f"Name: {self.name}\n")
            ug.write(f"Age: {self.age}\n")
            ug.write(f"Gender: {self.gender}\n")
            ug.write(f"StudentId: {self.studentId}\n")
            ug.write(f"Department: {self.department}\n")
            ug.write(f"Program: {self.program}\n")
            ug.write(f"Semester: {self.semester}\n")
            ug.write(f"CGPA: {self.CGPA}\n")
    def printdetaislfromfile(self):
        if os.path.exists(f"{self.studentId}.txt"):
            with open(f"{self.studentId}.txt") as ug:
                while True:
                    line = ug.readline()
                    if not line:
                        break
                    print(line,end ="")
        else:
            print(f"Details not found for {self.studentId}")
    def getdetailsfromfile(self):
        try:
            with open(f"{self.studentId}.txt", "r") as ug:
                for line in ug:
                    line = line.strip()  

                    if line.startswith("Name:"):
                        self.name = line.split(":", 1)[1].strip()
                    elif line.startswith("Age:"):
                        self.age = int(line.split(":", 1)[1].strip())
                    elif line.startswith("Gender:"):
                        self.gender = line.split(":", 1)[1].strip()
                    elif line.startswith("StudentId:"):
                        self.studentId = line.split(":", 1)[1].strip()
                    elif line.startswith("Department:"):
                        self.department = line.split(":", 1)[1].strip()
                    elif line.startswith("Program:"):
                        self.program = line.split(":", 1)[1].strip()
                    elif line.startswith("Semester:"):
                        self.semester = int(line.split(":", 1)[1].strip())
                    elif line.startswith("CGPA:"):
                        self.CGPA = float(line.split(":", 1)[1].strip())
                        
        except FileNotFoundError:
            print(f"File {self.studentId}.txt not found!")
    def undergraduateMenu(self):
        while True:
            print("""Under Graduate Menu:
           1. Update Details
           2. Check Details
           3. Exit""")
            choice = validateInteger("choice")

            if choice == 1:
                while True:
                    print("""Menu: 
                    1. Update Name
                    2. Update Age
                    3. Update Gender
                    4. Update StudentId
                    5. Update Department and Program
                    6. Update Program
                    7. Update Semester
                    8. Update CGPA
                    9. Exit""")
                    choice = validateInteger("choice")
                    if choice == 1:
                        self.setname()
                        self.writedetailstofile()
                    elif choice == 2:
                        self.setage()
                        self.writedetailstofile()
                    elif choice == 3:
                        self.setgender()
                        self.writedetailstofile()
                    elif choice == 4:
                        oldname = self.studentId
                        self.setStudentId()
                        if os.path.exists(f"{oldname}.txt"):
                            if os.path.exists(f"{self.studentId}.txt"):
                                os.remove(f"{self.studentId}.txt")  
                                os.rename(f"{oldname}.txt", f"{self.studentId}.txt")
                        self.writedetailstofile()
                    elif choice == 5:
                        self.setDepartment()
                        self.setDepartment()
                        self.setProgram()
                        self.writedetailstofile()
                    elif choice == 6:
                        self.setProgram()
                        self.writedetailstofile()
                    elif choice == 7:
                        self.setSemester()
                        self.writedetailstofile()
                    elif choice == 8:
                        self.setCGPA()
                        self.writedetailstofile()
                    elif choice == 9:
                        break
                    else:
                        print("Choose a valid option")
            elif choice == 2:
                print(f"Details of Student {self.studentId}")
                self.printdetaislfromfile()
            elif choice == 3:
                return
            else:
                print("Choose a valid option")

                    


#this is a class for graduate students , it is derived from student class and is grand child of university member class
class graduate(student):
    #this class variable will keep track of the number of undergraduate students
    numberOfGraduates = 0
    def __init__(self,name = "",age = "",gender = "",studentId = "",cgpa = 0.0 , semester = 0 , department = "" , program = ""):
        #this calls the constructor of the student class
        super().__init__(name,age,gender,studentId,cgpa)
        self.__semester = semester
        self.__department = department
        self.__program = program
        graduate.numberOfGraduates += 1
    @property
    def semester(self):
        return self.__semester
    @semester.setter
    def semester(self,semester):
        self.__semester = semester
    def setSemester(self):


        program_semesters = {
    "Master of Science": 4,
    "Master of Arts": 4,
    "Master of Business Administration": 4,
    "Master of Education": 4,
    "Master of Engineering": 4,
    "Master of Fine Arts": 4,
    "Master of Laws": 4,
    "Master of Public Health": 4,
    "Master of Computer Science": 4,
    "Master of Social Work": 4,
    "Master of Philosophy": 4,
    "Doctor of Philosophy": 6,
    "Doctor of Education": 6,
    "Doctor of Business Administration": 6,
    "Doctor of Medicine": 8,
    "Bachelor of Science": 8,
    "Bachelor of Arts": 8,
    "Bachelor of Business Administration": 8,
    "Bachelor of Engineering": 8,
    "Bachelor of Computer Science": 8
}
        while True:
            try:
                if not self.__program:
                    print("Choose a program first")
                    break
                else:
                    self.__semester = int(input("Enter semester: "))
                    if self.__semester < 1 or self.__semester > 10:
                        print("Invalid semester number!")
                        continue
                    elif self.__semester > program_semesters[self.__program]:
                        print("Invalid semester")
                        continue
                    return
            except ValueError:
                print("Enter a valid integer")
    @property
    def department(self):
        return self.__department
    @department.setter
    def department(self,department):
        self.__department = department
    def setDepartment(self):
        departments = [
    "Department of Computer Science",
    "Department of Software Engineering",
    "Department of Artificial Intelligence",
    "Department of Data Science",
    "Department of Cyber Security",
    "Department of Information Technology",
    "Department of Electrical Engineering",
    "Department of Mechanical Engineering",
    "Department of Civil Engineering",
    "Department of Biotechnology",
    "Department of Chemistry",
    "Department of Physics",
    "Department of Mathematics",
    "Department of Psychology",
    "Department of Business Administration",
    "Department of Economics",
    "Department of English",
    "Department of Media and Communication",
    "Department of International Relations",
    "Department of Political Science"
    ]

        while True:
            print("Available Departments: ")
            for d in departments:
                print(" -",d)
            self.__department = input("Enter department from the list above(case-sensitive): ")
            if not self.__department in departments:
                print("Choose department fromt the list")
                continue
            break


    @property
    def program(self):
        return self.__program
    @program.setter
    def program(self,program):
        self.__program = program
    def setProgram(self):
        
        programs_by_department_graduate = {
    "Department of Computer Science": [
        "Master of Computer Science",
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Software Engineering": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Artificial Intelligence": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Data Science": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Cyber Security": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Information Technology": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Electrical Engineering": [
        "Master of Engineering",
        "Doctor of Philosophy"
    ],
    "Department of Mechanical Engineering": [
        "Master of Engineering",
        "Doctor of Philosophy"
    ],
    "Department of Civil Engineering": [
        "Master of Engineering",
        "Doctor of Philosophy"
    ],
    "Department of Biotechnology": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Chemistry": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Physics": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Mathematics": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Psychology": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Business Administration": [
        "Master of Business Administration",
        "Doctor of Business Administration",
        "Doctor of Philosophy"
    ],
    "Department of Economics": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of English": [
        "Master of Arts",
        "Doctor of Philosophy"
    ],
    "Department of Media and Communication": [
        "Master of Arts",
        "Doctor of Philosophy"
    ],
    "Department of International Relations": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Education": [
        "Master of Education",
        "Doctor of Education",
        "Doctor of Philosophy"
    ],
    "Department of Political Science": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Sociology": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of History": [
        "Master of Arts",
        "Doctor of Philosophy"
    ],
    "Department of Philosophy": [
        "Master of Arts",
        "Doctor of Philosophy"
    ],
    "Department of Fine Arts": [
        "Master of Fine Arts",
        "Doctor of Philosophy"
    ],
    "Department of Law": [
        "Master of Laws",
        "Doctor of Philosophy"
    ],
    "Department of Medicine": [
        "Doctor of Medicine",
        "Doctor of Philosophy"
    ],
    "Department of Pharmacy": [
        "Master of Science",
        "Doctor of Philosophy"
    ],
    "Department of Environmental Science": [
        "Master of Science",
        "Doctor of Philosophy"
    ]
}







        while True:
            print("Available Programs in ",self.__department)
            for p in programs_by_department_graduate[self.__department]:
                print(' -',p)
            self.__program = input(f"Enter program from the list above: ")
            if not self.__program in programs_by_department_graduate[self.__department]:
                print("Enter a valid program!")
                continue
            break

    def printDetails(self):
        super().printDetails()
        print(f"Department: {self.__department}\nProgram: {self.__program}\nSemester: {self.__semester}")

    def writedetailstofile(self):
        with open(f"{self.studentId}.txt","w") as ug:
            ug.write(f"Name: {self.name}\n")
            ug.write(f"Age: {self.age}\n")
            ug.write(f"Gender: {self.gender}\n")
            ug.write(f"StudentId: {self.studentId}\n")
            ug.write(f"Department: {self.department}\n")
            ug.write(f"Program: {self.program}\n")
            ug.write(f"Semester: {self.semester}\n")
            ug.write(f"CGPA: {self.CGPA}\n")
    def printdetaislfromfile(self):
        if os.path.exists(f"{self.studentId}.txt"):
            with open(f"{self.studentId}.txt") as ug:
                while True:
                    line = ug.readline()
                    if not line:
                        break
                    print(line,end ="")
        else:
            print(f"Details not found for {self.studentId}")
    def getdetailsfromfile(self):
        try:
            with open(f"{self.studentId}.txt", "r") as ug:
                for line in ug:
                    line = line.strip() 

                    if line.startswith("Name:"):
                        self.name = line.split(":", 1)[1].strip()
                    elif line.startswith("Age:"):
                        self.age = int(line.split(":", 1)[1].strip())
                    elif line.startswith("Gender:"):
                        self.gender = line.split(":", 1)[1].strip()
                    elif line.startswith("StudentId:"):
                        self.studentId = line.split(":", 1)[1].strip()
                    elif line.startswith("Department:"):
                        self.department = line.split(":", 1)[1].strip()
                    elif line.startswith("Program:"):
                        self.program = line.split(":", 1)[1].strip()
                    elif line.startswith("Semester:"):
                        self.semester = int(line.split(":", 1)[1].strip())
                    elif line.startswith("CGPA:"):
                        self.CGPA = float(line.split(":", 1)[1].strip())
        except FileNotFoundError:
            print(f"File {self.studentId}.txt not found!")
    def graduateMenu(self):
        while True:
            print("""Under Graduate Menu:
           1. Update Details
           2. Check Details
           3. Exit""")
            choice = validateInteger("choice")

            if choice == 1:
                while True:
                    print("""Menu: 
                    1. Update Name
                    2. Update Age
                    3. Update Gender
                    4. Update StudentId
                    5. Update Department and Program
                    6. Update Program
                    7. Update Semester
                    8. Update CGPA
                    9. Exit""")
                    choice = validateInteger("choice")
                    if choice == 1:
                        self.setname()
                        self.writedetailstofile()
                    elif choice == 2:
                        self.setage()
                        self.writedetailstofile()
                    elif choice == 3:
                        self.setgender()
                        self.writedetailstofile()
                    elif choice == 4:
                        oldname = self.studentId
                        self.setStudentId()
                        if os.path.exists(f"{oldname}.txt"):
                            if os.path.exists(f"{self.studentId}.txt"):
                                os.remove(f"{self.studentId}.txt")  
                                os.rename(f"{oldname}.txt", f"{self.studentId}.txt")
                        self.writedetailstofile()
                    elif choice == 5:
                        self.setDepartment()
                        self.setDepartment()
                        self.setProgram()
                        self.writedetailstofile()
                    elif choice == 6:
                        self.setProgram()
                        self.writedetailstofile()
                    elif choice == 7:
                        self.setSemester()
                        self.writedetailstofile()
                    elif choice == 8:
                        self.setCGPA()
                        self.writedetailstofile()
                    elif choice == 9:
                        break
                    else:
                        print("Choose a valid option")
            elif choice == 2:
                print(f"Details of Student {self.studentId}")
                self.printdetaislfromfile()
            elif choice == 3:
                return
            else:
                print("Choose a valid option")

                    

class professor(universitymember):
    numberOfProfessors = 0
    def __init__(self,name = "",age = 0 , gender = "" , employeeId = "", department = "", designation = "", salary = 0.0):
        super().__init__(name,age,gender)
        self.__employeeId = employeeId
        self.__department = department
        self.__designation = designation
        self.__salary = salary
        professor.numberOfProfessors += 1
    @property
    def employeeId(self):
        return self.__employeeId
    @employeeId.setter
    def employeeId(self,employeeId):
        self.__employeeId = employeeId
    def setEmployeeId(self):
        while True:
            self.__employeeId = input("Enter your EmployeeId (e.g E2034376279): ")
            if os.path.exists(f"{self.__employeeId}.txt"):
                print("Employee Id exists")
                continue
            elif len(self.employeeId) != 11:
                print("Enter a valid Employee Id: ")
                continue
            if self.__employeeId[0] not  in ["E","e"]:
                print("Enter a valid Employee Id: ")
            elif not self.__employeeId[1:].isdigit():
                print("Enter a valid Employee Id: ")
            
            else:
                break
        return self.employeeId
    @property
    def department(self):
        return self.__department
    @department.setter
    def department(self,department):
        self.__department = department
    def setDepartment(self):
        departments = [
    "Department of Computer Science",
    "Department of Software Engineering",
    "Department of Artificial Intelligence",
    "Department of Data Science",
    "Department of Cyber Security",
    "Department of Information Technology",
    "Department of Electrical Engineering",
    "Department of Mechanical Engineering",
    "Department of Civil Engineering",
    "Department of Biotechnology",
    "Department of Chemistry",
    "Department of Physics",
    "Department of Mathematics",
    "Department of Psychology",
    "Department of Business Administration",
    "Department of Economics",
    "Department of English",
    "Department of Media and Communication",
    "Department of International Relations",
    "Department of Political Science"
    ]
        print("Available Departments:")
        for d in departments:
            print(" -",d)
        while True:
            self.__department = input("Enter Department: ")
            if not self.__department in departments:
                print("Choose department from the list")
                continue
            else:
                return
    @property
    def designation(self):
        return self.__designation
    @designation.setter
    def designation(self,designation):
        self.__designation = designation
    def setDesignation(self):
        departments_with_designations = {
    "Department of Computer Science": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Visiting Professor"
    ],
    "Department of Software Engineering": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Fellow"
    ],
    "Department of Artificial Intelligence": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Scientist"
    ],
    "Department of Data Science": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Data Research Fellow"
    ],
    "Department of Cyber Security": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Specialist"
    ],
    "Department of Information Technology": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "IT Research Fellow"
    ],
    "Department of Electrical Engineering": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Mechanical Engineering": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Civil Engineering": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Biotechnology": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Scientist"
    ],
    "Department of Chemistry": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Physics": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Fellow"
    ],
    "Department of Mathematics": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Psychology": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Clinical Supervisor"
    ],
    "Department of Business Administration": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Adjunct Professor"
    ],
    "Department of Economics": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Fellow"
    ],
    "Department of English": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer"
    ],
    "Department of Media and Communication": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Media Researcher"
    ],
    "Department of International Relations": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Analyst"
    ],
    "Department of Political Science": [
        "Professor",
        "Associate Professor",
        "Assistant Professor",
        "Lecturer",
        "Research Scholar"
    ]
}

        print("Available Designations: ",self.__department)
        for d in departments_with_designations[self.__department]:
            print(" -",d)
        self.__designation = input("Enter Designation: ")
        while True:
            if not self.__designation in departments_with_designations[self.__department]:
                print("Choose designation from the list")
                continue
            break
    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,salary):
        self.__salary = salary
    def setSalary(self):
        departments_with_salaries = {
    "Department of Computer Science": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Visiting Professor": 5000
    },
    "Department of Software Engineering": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Fellow": 4000
    },
    "Department of Artificial Intelligence": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Scientist": 4200
    },
    "Department of Data Science": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Data Research Fellow": 4300
    },
    "Department of Cyber Security": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Specialist": 4100
    },
    "Department of Information Technology": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "IT Research Fellow": 3900
    },
    "Department of Electrical Engineering": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Mechanical Engineering": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Civil Engineering": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Biotechnology": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Scientist": 4200
    },
    "Department of Chemistry": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Physics": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Fellow": 4000
    },
    "Department of Mathematics": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Psychology": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Clinical Supervisor": 4700
    },
    "Department of Business Administration": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Adjunct Professor": 3500
    },
    "Department of Economics": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Fellow": 4000
    },
    "Department of English": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000
    },
    "Department of Media and Communication": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Media Researcher": 3700
    },
    "Department of International Relations": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Analyst": 3800
    },
    "Department of Political Science": {
        "Professor": 8000,
        "Associate Professor": 6000,
        "Assistant Professor": 4500,
        "Lecturer": 3000,
        "Research Scholar": 2800
    }
       }

        self.__salary = departments_with_salaries[self.__department][self.__designation]
    def printDetails(self):
        super().printDetails()
        print(f"EmployeeId: {self.__employeeId}\nDepartment: {self.__department}\nDesignation: {self.__designation}\nSalary: {self.__salary}")
    def writedetailstofile(self):
        with open(f"{self.employeeId}.txt","w") as prof:
            prof.write(f"Name: {self.name}\n")
            prof.write(f"Age: {self.age}\n")
            prof.write(f"Gender: {self.gender}\n")
            prof.write(f"EmployeeId: {self.employeeId}\n")
            prof.write(f"Department: {self.department}\n")
            prof.write(f"Designation: {self.designation}\n")
            prof.write(f"Salary: {self.salary}\n")
    def getdetailsfromfile(self): 
        if os.path.exists(f"{self.employeeId}.txt"):
            with open(f"{self.employeeId}.txt") as emp:
                for line in emp:
                    line = line.strip()
                    if line.startswith("Name:"):
                        self.name = line.split(":", 1)[1].strip()
                    elif line.startswith("Age:"):
                        self.age = line.split(":", 1)[1].strip()
                    elif line.startswith("Gender: "):
                        self.gender = line.split(":", 1)[1].strip()
                    elif line.startswith("EmployeeId:"):
                        self.employeeId = line.split(":", 1)[1].strip()
                    elif line.startswith("Department:"):
                        self.department = line.split(":", 1)[1].strip()
                    elif line.startswith("Designation:"):
                        self.designation = line.split(":", 1)[1].strip()
                    elif line.startswith("Salary:"):
                        self.salary = float(line.split(":", 1)[1].strip()) 
        else:
            print(f"File {self.employeeId}.txt not found!")
    def printdetaislfromfile(self):
        if os.path.exists(f"{self.employeeId}.txt"):
            with open(f"{self.employeeId}.txt") as emp:
                while True:
                    line = emp.readline()
                    if not line:
                        break
                    print(line,end ="")
        else:
            print(f"Details not found for {self.employeeId}")
    def professorMenu(self):
        while True:
            print("""Professor Menu:
            1. Update Details
            2. Check Details
            3. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                while True:
                    print("""Menu: 
                    1. Update Name
                    2. Update Age
                    3. Update Gender
                    4. Update EmployeeId
                    5. Update Department and Designation
                    6. Update Designation
                    7. Update Salary
                    8. Exit""")
                    choice = validateInteger("choice")
                    if choice == 1:
                        self.setname()
                        self.writedetailstofile()
                    elif choice == 2:
                        self.setage()
                        self.writedetailstofile()
                    elif choice == 3:
                        self.setgender()
                        self.writedetailstofile()
                    elif choice == 4:
                        oldname = self.employeeId
                        self.setEmployeeId()
                        if os.path.exists(f"{oldname}.txt"):
                            if os.path.exists(f"{self.employeeId}.txt"):
                                os.remove(f"{self.employeeId}.txt")  
                                os.rename(f"{oldname}.txt", f"{self.employeeId}.txt")
                        self.writedetailstofile()
                        
                    elif choice == 5:
                        self.setDepartment()
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 6:
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 7:
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 8:
                        break
            elif choice == 2:
                self.printdetaislfromfile()
            elif choice == 3:
                break
            else:
                print("Invalid choice")
#this class is for staff members , it is derived from university member class
class staffMember(universitymember):
    numberOfStaffMembers = 0
    def __init__(self,name = "",age = 0,gender = "", staffId = ""):
        super().__init__(name,age,gender)
        self.__staffId = staffId
        staffMember.numberOfStaffMembers += 1
    @property
    def staffId(self):
        return self.__staffId
    @staffId.setter
    def staffId(self,staffId):
        self.__staffId = staffId
    def setStaffId(self):
        while True:
            self.__staffId = input("Enter your StaffId (e.g A2034376279 or M2024376279): ")
            if os.path.exists(f"{self.__staffId}.txt"):
                print("Staff Id already exists")
                continue
            elif len(self.staffId) != 11:
                print("Enter a valid Staff Id: ")
                continue
            if self.__staffId[0] not  in ["A","a","M","m"]:
                print("Enter a valid Staff Id: ")
            elif not self.__staffId[1:].isdigit():
                print("Enter a valid Staff Id: ")
            
            else:
                break
        return self.staffId
    def printDetails(self):
        super().printDetails()
        print("StaffId: ",self.__staffId)
#this class is for admin role , it is derived from staff member class and is grand child of university member class
class admin(staffMember):
    numberOfAdmins = 0
    def __init__(self,name = "",age = 0,gender = "", staffId = "",department ="", designation = "",salary = 0):
        super().__init__(name,age,gender,staffId)
        self.department = department
        self.designation = designation
        self.salary = salary
        admin.numberOfAdmins += 1
    @property
    def department(self):
        return self.__department
    @department.setter
    def department(self,department):
        self.__department = department
    def setDepartment(self):
        departments = [
    "Top-Level Administration",
    "Academic Administration",
    "Administrative & Support Offices",
    "Student Affairs & Services",
    "IT & Technical Staff",
    "General Support"
]
        print("Available Departments:")
        for d in departments:
            print(" -",d)
        while True:
            self.__department = input("Enter Department: ")
            if not self.__department in departments:
                print("Choose department from the list")
                continue
            break


    @property
    def designation(self):
        return self.__designation
    @designation.setter
    def designation(self,designation):
        self.__designation = designation
    def setDesignation(self):
        admin_staff_by_department = {
    "Top-Level Administration": [
        "Chancellor",
        "Pro-Chancellor",
        "Vice Chancellor",
        "Pro-Vice Chancellor",
        "Rector",
        "Registrar"
    ],

    "Academic Administration": [
        "Dean of Faculty",
        "Associate Dean",
        "Director",
        "Controller of Examinations",
        "Additional Controller of Examinations",
        "Deputy Controller of Examinations",
        "Assistant Controller of Examinations"
    ],

    "Administrative & Support Offices": [
        "Deputy Registrar",
        "Assistant Registrar",
        "Director of Administration",
        "Deputy Director of Administration",
        "Assistant Director of Administration",
        "HR Manager",
        "HR Officer",
        "Finance Director",
        "Chief Financial Officer",
        "Deputy Director Finance",
        "Accounts Officer",
        "Internal Auditor"
    ],

    "Student Affairs & Services": [
        "Director of Student Affairs",
        "Deputy Director Student Affairs",
        "Career Services Officer",
        "Admission Officer",
        "Assistant Admission Officer",
        "Hostel Warden",
        "Deputy Warden",
        "Transport Officer"
    ],

    "IT & Technical Staff": [
        "Director IT",
        "System Administrator",
        "Network Administrator",
        "Database Administrator",
        "IT Officer",
        "Lab Supervisor",
        "Lab Technician"
    ],

    "General Support": [
        "Public Relations Officer",
        "Communication Officer",
        "Personal Secretary",
        "Office Assistant",
        "Clerk",
        "Junior Clerk",
        "Receptionist",
        "Data Entry Operator",
        "Record Keeper"
    ]
}
        print("Available Designations: ",self.__department)
        for d in admin_staff_by_department[self.__department]:
            print(" -",d)
        self.__designation = input("Enter Designation: ")
        while True:
            self.__designation = input("Enter Designation: ")
            if not self.__designation in admin_staff_by_department[self.__department]:
                print("Choose designation from the list")
                continue
            break

    def setSalary(self):
        salaries = {
    # Top-Level Administration
    "Chancellor": 500000,
    "Pro-Chancellor": 450000,
    "Vice Chancellor": 400000,
    "Pro-Vice Chancellor": 350000,
    "Rector": 300000,
    "Registrar": 250000,

    # Academic Administration
    "Dean of Faculty": 220000,
    "Associate Dean": 200000,
    "Director": 180000,
    "Controller of Examinations": 180000,
    "Additional Controller of Examinations": 160000,
    "Deputy Controller of Examinations": 140000,
    "Assistant Controller of Examinations": 120000,

    # Administrative & Support Offices
    "Deputy Registrar": 140000,
    "Assistant Registrar": 120000,
    "Director of Administration": 180000,
    "Deputy Director of Administration": 150000,
    "Assistant Director of Administration": 130000,
    "HR Manager": 150000,
    "HR Officer": 100000,
    "Finance Director": 200000,
    "Chief Financial Officer": 220000,
    "Deputy Director Finance": 150000,
    "Accounts Officer": 100000,
    "Internal Auditor": 120000,

    # Student Affairs & Services
    "Director of Student Affairs": 160000,
    "Deputy Director Student Affairs": 130000,
    "Career Services Officer": 100000,
    "Admission Officer": 100000,
    "Assistant Admission Officer": 80000,
    "Hostel Warden": 90000,
    "Deputy Warden": 70000,
    "Transport Officer": 80000,

    # IT & Technical Staff
    "Director IT": 180000,
    "System Administrator": 120000,
    "Network Administrator": 110000,
    "Database Administrator": 120000,
    "IT Officer": 100000,
    "Lab Supervisor": 90000,
    "Lab Technician": 70000,

    # General Support
    "Public Relations Officer": 100000,
    "Communication Officer": 90000,
    "Personal Secretary": 85000,
    "Office Assistant": 60000,
    "Clerk": 50000,
    "Junior Clerk": 40000,
    "Receptionist": 45000,
    "Data Entry Operator": 50000,
    "Record Keeper": 45000
}
        self.salary = salaries[self.__designation]
    def writedetailstofile(self):
        with open(f"{self.staffId}.txt","w") as adm:
            adm.write(f"Name: {self.name}\n")
            adm.write(f"Age: {self.age}\n")
            adm.write(f"Gender: {self.gender}\n")
            adm.write(f"StaffId: {self.staffId}\n")
            adm.write(f"Department: {self.department}\n")
            adm.write(f"Designation: {self.designation}\n")
            adm.write(f"Salary: {self.salary}\n")
    def getdetailsfromfile(self):
        if os.path.exists(f"{self.staffId}.txt"):
            with open(f"{self.staffId}.txt") as adm:
                for line in adm:
                    line = line.strip()
                    if line.startswith("Name:"):
                        self.name = line.split(":", 1)[1].strip()
                    elif line.startswith("Age:"):
                        self.age = line.split(":", 1)[1].strip()
                    elif line.startswith("Gender: "):
                        self.gender = line.split(":", 1)[1].strip()
                    elif line.startswith("StaffId:"):
                        self.staffId = line.split(":", 1)[1].strip()
                    elif line.startswith("Department:"):
                        self.department = line.split(":", 1)[1].strip()
                    elif line.startswith("Designation:"):
                        self.designation = line.split(":", 1)[1].strip()
                    elif line.startswith("Salary:"):
                        self.salary = float(line.split(":", 1)[1].strip())
        else:
            print(f"File {self.staffId}.txt not found!")
    def printdetaislfromfile(self):
        if os.path.exists(f"{self.staffId}.txt"):
            with open(f"{self.staffId}.txt") as adm:
                while True:
                    line = adm.readline()
                    if not line:
                        break
                    print(line,end ="")
        else:
            print(f"Details not found for {self.staffId}")

    def adminMenu(self):
        while True:
            print("""Professor Menu:
            1. Update Details
            2. Check Details
            3. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                while True:
                    print("""Menu: 
                    1. Update Name
                    2. Update Age
                    3. Update Gender
                    4. Update StaffId
                    5. Update Department and Designation
                    6. Update Designation
                    7. Update Salary
                    8. Exit""")
                    choice = validateInteger("choice")
                    if choice == 1:
                        self.setname()
                        self.writedetailstofile()
                    elif choice == 2:
                        self.setage()
                        self.writedetailstofile()
                    elif choice == 3:
                        self.setgender()
                        self.writedetailstofile()
                    elif choice == 4:
                        oldname = self.staffId
                        self.setStaffId()
                        if os.path.exists(f"{oldname}.txt"):
                            if os.path.exists(f"{self.staffId}.txt"):
                                os.remove(f"{self.staffId}.txt")  
                                os.rename(f"{oldname}.txt", f"{self.staffId}.txt")
                        self.writedetailstofile()
                    elif choice == 5:
                        self.setDepartment()
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 6:
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 7:
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 8:
                        break
            elif choice == 2:
                self.printdetaislfromfile()
            elif choice == 3:
                break
            else:
                print("Invalid choice")
#this class is for maintainence staff role , it is derived from staff member class and is grand child of university member class
class maintanencestaff(staffMember):
    numberOfMaintanencestaff = 0
    def __init__(self,name = "",age = 0,gender = "", staffId = "",department ="", designation = "",salary = 0):
        super().__init__(name,age,gender,staffId)
        self.department = department
        self.designation = designation
        self.salary = salary
        maintanencestaff.numberOfMaintanencestaff += 1
    @property
    def department(self):
        return self.__department
    @department.setter
    def department(self,department):
        self.__department = department
    def setDepartment(self):
        departments = [
    "Facility Management",
    "Security",
    "Transport",
    "Housekeeping",
    "Grounds & Gardening",
    "Electrical & Mechanical"
]

        print("Available Departments:")
        for d in departments:
            print(" -",d)
        while True:
            self.__department = input("Enter Department: ")
            if not self.__department in departments:
                print("Choose department from the list")
                continue
            break


    @property
    def designation(self):
        return self.__designation
    @designation.setter
    def designation(self,designation):
        self.__designation = designation
    def setDesignation(self):
        staff_by_department = {
    "Facility Management": [
        "Facility Manager",
        "Assistant Facility Manager",
        "Maintenance Supervisor",
        "Maintenance Worker"
    ],

    "Security": [
        "Chief Security Officer",
        "Deputy Security Officer",
        "Security Guard"
    ],

    "Transport": [
        "Transport Manager",
        "Transport Supervisor",
        "Driver",
        "Mechanic"
    ],

    "Housekeeping": [
        "Housekeeping Supervisor",
        "Janitor",
        "Cleaner"
    ],

    "Grounds & Gardening": [
        "Head Gardener",
        "Gardener",
        "Groundskeeper"
    ],

    "Electrical & Mechanical": [
        "Chief Engineer",
        "Assistant Engineer",
        "Technician",
        "Electrician",
        "Plumber"
    ]
}

        print("Available Designations: ",self.__department)
        for d in staff_by_department[self.__department]:
            print(" -",d)
        while True:
            self.__designation = input("Enter Designation: ")
            if not self.__designation in staff_by_department[self.__department]:
                print("Choose designation from the list")
                continue
            break

    def setSalary(self):
        salaries = {
    # Facility Management
    "Facility Manager": 150000,
    "Assistant Facility Manager": 100000,
    "Maintenance Supervisor": 80000,
    "Maintenance Worker": 50000,

    # Security
    "Chief Security Officer": 120000,
    "Deputy Security Officer": 90000,
    "Security Guard": 50000,

    # Transport
    "Transport Manager": 120000,
    "Transport Supervisor": 90000,
    "Driver": 60000,
    "Mechanic": 70000,

    # Housekeeping
    "Housekeeping Supervisor": 70000,
    "Janitor": 40000,
    "Cleaner": 35000,

    # Grounds & Gardening
    "Head Gardener": 60000,
    "Gardener": 45000,
    "Groundskeeper": 40000,

    # Electrical & Mechanical
    "Chief Engineer": 180000,
    "Assistant Engineer": 120000,
    "Technician": 80000,
    "Electrician": 70000,
    "Plumber": 65000
}
        self.salary = salaries[self.__designation]
    def writedetailstofile(self):
        with open(f"{self.staffId}.txt","w") as adm:
            adm.write(f"Name: {self.name}\n")
            adm.write(f"Age: {self.age}\n")
            adm.write(f"Gender: {self.gender}\n")
            adm.write(f"StaffId: {self.staffId}\n")
            adm.write(f"Department: {self.department}\n")
            adm.write(f"Designation: {self.designation}\n")
            adm.write(f"Salary: {self.salary}\n")
    def getdetailsfromfile(self):
        if os.path.exists(f"{self.staffId}.txt"):
            with open(f"{self.staffId}.txt") as adm:
                for line in adm:
                    line = line.strip()
                    if line.startswith("Name:"):
                        self.name = line.split(":", 1)[1].strip()
                    elif line.startswith("Age:"):
                        self.age = line.split(":", 1)[1].strip()
                    elif line.startswith("Gender: "):
                        self.gender = line.split(":", 1)[1].strip()
                    elif line.startswith("StaffId:"):
                        self.staffId = line.split(":", 1)[1].strip()
                    elif line.startswith("Department:"):
                        self.department = line.split(":", 1)[1].strip()
                    elif line.startswith("Designation:"):
                        self.designation = line.split(":", 1)[1].strip()
                    elif line.startswith("Salary:"):
                        self.salary = float(line.split(":", 1)[1].strip())
        else:
            print(f"File {self.staffId}.txt not found!")
    def printdetaislfromfile(self):
        if os.path.exists(f"{self.staffId}.txt"):
            with open(f"{self.staffId}.txt") as adm:
                while True:
                    line = adm.readline()
                    if not line:
                        break
                    print(line,end ="")
        else:
            print(f"Details not found for {self.staffId}")

    def maintanencestaffmenu(self):
        while True:
            print("""Professor Menu:
            1. Update Details
            2. Check Details
            3. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                while True:
                    print("""Menu: 
                    1. Update Name
                    2. Update Age
                    3. Update Gender
                    4. Update StaffId
                    5. Update Department and Designation
                    6. Update Designation
                    7. Update Salary
                    8. Exit""")
                    choice = validateInteger("choice")
                    if choice == 1:
                        self.setname()
                        self.writedetailstofile()
                    elif choice == 2:
                        self.setage()
                        self.writedetailstofile()
                    elif choice == 3:
                        self.setgender()
                        self.writedetailstofile()
                    elif choice == 4:
                        oldname = self.staffId
                        self.setStaffId()
                        if os.path.exists(f"{oldname}.txt"):
                            if os.path.exists(f"{self.staffId}.txt"):
                                os.remove(f"{self.staffId}.txt")  
                                os.rename(f"{oldname}.txt", f"{self.staffId}.txt")
                        self.writedetailstofile()
                    elif choice == 5:
                        self.setDepartment()
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 6:
                        self.setDesignation()
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 7:
                        self.setSalary()
                        self.writedetailstofile()
                    elif choice == 8:
                        break
            elif choice == 2:
                self.printdetaislfromfile()
            elif choice == 3:
                break
            else:
                print("Invalid choice")


def Addmembers():
    member_id = None
    while True:
        print("""Members:
        1. Student
        2. Professor
        3. Staff
        4. Exit""")
        choice = validateInteger("choice")
        if choice == 1:
            print("""Student Type:
            1. Under Graduate
            2. Graduate
            3. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                member = undergraduate()
                member.setname()
                member.setage()
                member.setgender()
                member_id = member.setStudentId()
                member.setDepartment()
                member.setProgram()
                member.setSemester()
                member.setCGPA()
                member.writedetailstofile()
                print("Undergraduate student added successfully!")
                member.printdetaislfromfile()
                if os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
                elif not os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
            elif choice == 2:
                member = graduate()
                member.setname()
                member.setage()
                member.setgender()
                member_id =member.setStudentId()
                member.setDepartment()
                member.setProgram()
                member.setSemester()
                member.setCGPA()
                member.writedetailstofile()
                print("Graduate student added successfully!")
                member.printdetaislfromfile()
                if os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
                elif not os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
            elif choice == 3:
                break
            else:
                print("Choose a valid option")
        elif choice == 2:
            member = professor()
            member.setname()
            member.setage()
            member.setgender()
            member_id=member.setEmployeeId()
            member.setDepartment()
            member.setDesignation()
            member.setSalary()
            member.writedetailstofile()
            print("Professor added successfully!")
            member.printdetaislfromfile()
            if os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
            elif not os.path.exists("members.txt"):
                with open("members.txt","a") as mem:
                    mem.write(f"{member_id}\n")
        elif choice == 3:
            print("""Staff Type:
            1. Admin Staff
            2. Maintanence Staff
            3. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                member = admin()
                member.setname()
                member.setage()
                member.setgender()
                member_id= member.setStaffId()
                member.setDepartment()
                member.setDesignation()
                member.setSalary()
                member.writedetailstofile()
                print("Admin staff added successfully!")
                member.printdetaislfromfile()
                if os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
                elif not os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
            elif choice == 2:
                member = maintanencestaff()
                member.setname()
                member.setage()
                member.setgender()
                member_id= member.setStaffId()
                member.setDepartment()
                member.setDesignation()
                member.setSalary()
                member.writedetailstofile()
                print("Maintanence staff added successfully!")
                member.printdetaislfromfile()
                if os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
                elif not os.path.exists("members.txt"):
                    with open("members.txt","a") as mem:
                        mem.write(f"{member_id}\n")
            else:
                print("Choose a valid option")
        elif choice == 4:
            break
        else:
            print("Choose a valid option")
    if os.path.exists("members.txt"):
        with open("members.txt","a") as mem:
            mem.write(f"{member_id}\n")
    elif not os.path.exists("members.txt"):
        with open("members.txt","a") as mem:
            mem.write(f"{member_id}\n")


def mainmenu():
    print("Welcome to University Management System")
    while True:

        print("""Main Menu:
        1. Add University Member
        2. Update Details Of A University Member
        3. Display Details Of A Univeristy Member
        4. Display Details Of All University Members
        5. Remove a univeristy Member
        6. Exit""")
        choice = validateInteger("choice")
        if choice == 1:
            Addmembers()
            
        elif choice == 2:
            print("""Members: 
            1. Student
            2. Professor
            3. Staff
            4. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                studentId = input("Enter StudentId of the student: ")
                ug = undergraduate(studentId=studentId)
                if ug.getdetailsfromfile():   
                    if ug.studentId == studentId:
                        ug.undergraduateMenu()
                else:
                    gr = graduate(studentId=studentId)
                    if gr.getdetailsfromfile():  
                        if gr.studentId == studentId:
                            gr.graduateMenu()
                    else:
                        print("Student not found")
            elif choice == 2:
                employeeId = input("Enter EmployeeId of the professor: ")
                prof = professor(employeeId=employeeId)
                prof.getdetailsfromfile()
                if prof.name:
                    prof.professorMenu()
                else:
                    print("Professor not found")
            elif choice == 3:
                print("Staff functionality not implemented yet.")
            elif choice == 4:
                continue
            else:
                print("Choose a valid option")
        elif choice == 3:
            print("""Members: 
            1. Student
            2. Professor
            3. Staff
            4. Exit""")
            choice = validateInteger("choice")
            if choice == 1:
                while True:
                    studentId = input("Enter StudentId of the student: ")
                    if len(studentId) != 11 or studentId[0].upper() not in ["F","S"] or not studentId[1:].isdigit():
                        print("Enter a valid student Id")
                        continue
                
                    if os.path.exists(f"{studentId}.txt"):
                        with open(f"{studentId}.txt") as ug:
                            for line in ug:
                                print(" -",line,end ="")
                        break
                    else:
                        print("Details not found")
                        return
            elif choice == 2:
                while True:
                    employeeId = input("Enter EmployeeId of the professor: ")
                    if len(employeeId) != 11 or employeeId[0].upper() not in ["E"] or not employeeId[1:].isdigit():
                        print("Enter a valid employee Id")
                        continue
                    if os.path.exists(f"{employeeId}.txt"):
                        with open(f"{employeeId}.txt") as ug:
                            for line in ug:
                                print(" -",line ,end="")
                        break
                    else:
                        print("Details not found")
                        return
            elif choice == 3:
                while True:
                    staffId = input("Enter staffId of the Staff Member: ")
                    if len(staffId) != 11 or staffId[0].upper() not in ["A","M"] or not staffId[1:].isdigit():
                        print("Enter a valid employee Id")
                        continue
                    if os.path.exists(f"{staffId}.txt"):
                        with open(f"{staffId}.txt") as ug:
                            for line in ug:
                                print(" -",line ,end="")
                        return
                    else:
                        print("Details not found")
                        return
            elif choice == 4:
                continue
            else:
                print("Choose a valid option")
        elif choice == 4:
            print("All University Members:")
            if os.path.exists("members.txt"):
                with open("members.txt") as mem:
                    for line in mem:
                        memberId = line.strip()
                        if os.path.exists(f"{memberId}.txt"):
                            print(f"Details of Member ID {memberId}:")
                            with open(f"{memberId}.txt") as memberFile:
                                for detail in memberFile:
                                    print(" -", detail, end="")
                            print("\n")
                        else:
                            print(f"Details not found for Member ID {memberId}")
            else:
                print("No members found.")
        elif choice == 5:
            while True:
                memberId = input("Enter the Student/Employee/Staff Id: ")
    
                
                if memberId[0].capitalize() in ["S", "F", "E", "A", "D"] and len(memberId) == 11:
                    with open("members.txt", "r") as mem:
                        members = [line.strip() for line in mem]

                    if memberId in members:
                        members.remove(memberId)  

                        
                        if os.path.exists(f"{memberId}.txt"):
                            os.remove(f"{memberId}.txt")

                        
                        with open("members.txt", "w") as mem:
                            for m in members:
                                mem.write(f"{m}\n")

                        print("Member removed successfully.")
                    else:
                        print("Member ID not found in members.txt.")
        
                    break   
                else:
                    print("Invalid ID format. Try again.")
                    continue

             

        elif choice == 6:
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Choose a valid option")

        

mainmenu()