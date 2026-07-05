class student:
    def __init__ (self,name,enrollment_number,stream,major,blood_group):
        self.name = name
        self.enrollment_number = enrollment_number
        self.stream = stream
        self.major = major
        self.blood_group = blood_group

    def __str__ (self):
        return (f"Name: {self.name} \nEnrollment Number: {self.enrollment_number} \nStream: {self.stream} \nMajor: {self.major} \nBlood Group: {self.blood_group}")
    

students = []

f = open("Student_List.txt", "r")
lines = f.readlines()
f.close()

for line in lines:
    parts = line.strip().split(",")
    s = student(parts[0], int(parts[1]), parts[2], parts[3], parts[4])
    students.append(s)
                

def search(search_id):
    try:
        search_id = int(search_id)
        for ideas in students:
            if search_id == ideas.enrollment_number:
                return ideas
        else:
            return "Student Not Found"
    except:
        return "value error"

def add_student(name, enrollment_number, stream, major, blood_group):
    f = open("Student_List.txt" , "a" , newline='\n')    
    f.write(f"{name},{enrollment_number},{stream},{major},{blood_group}\n")
    f.close()
    new_student = student(name, int(enrollment_number), stream, major, blood_group)
    students.append(new_student)

def remove(id):
    try:
        id = int(id)
        for student in students:
            if student.enrollment_number == id:
                students.remove(student)
                f = open("Student_List.txt", "w")
                for s in students:
                    f.write(f"{s.name},{s.enrollment_number},{s.stream},{s.major},{s.blood_group}\n")
                f.close()
                break
    except ValueError:
        return "Invalid Id"


    
    
                 



                

