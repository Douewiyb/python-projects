# Learning OOP code and using student grades as examples

# Student names and grades are stored in this list
students=[]

# Function turns students into a class and grades marks
class Student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def grade(self):
        if self.mark>=50:
            return "Pass"
        return "Fail"

# Function turns postgrads into a class and uses "Student" as a blueprint
class Postgrad(Student):
    def __init__(self,name,mark,supervisor):
        super().__init__(name,mark)
        self.supervisor=supervisor

    def grade(self):
        if self.mark>=65:
            return "Pass"
        return "Fail"

# Reads "marks.csv" and uses names and marks for Student and appends it into students
with open ("marks.csv","r") as f:
    next(f)
    for line in f:
        parts=line.strip().split(",")
        students.append(Student(parts[0],int(parts[1])))

# Finds the top mark for "students"
top = students[0]
for s in students:
    if s.mark > top.mark:
        top=s

# Function below calls for user input for name, grade and supervisors name
inp=input("Name: ")
inp2=int(input("Grade: "))
inp3=input("Supervisor name: ")
z=Postgrad(inp,inp2,inp3)

k=Student("ben",60)
n=Postgrad("Zoe",60,"Dr Lee")
people=[k,n]

# Prints the list of students and their marks along with the top student, also prints the users input to determine whether the postgrad passed or not
for s in students:
    print(s.name, s.grade())
print(f"Top: {top.name} {top.mark}")
print (z.name, z.grade(), z.supervisor)

for r in people:
    print(r.name, r.grade())

# |     Input    |     Expected    |     Output      | Pass |
# | Zoe 50 Dr Lee| Zoe Fail Dr Lee | Zoe Fail Dr Lee |  Yes |
# | Zoe 49 Dr Lee| Zoe Fail Dr Lee | Zoe Fail Dr Lee |  Yes |
# | Zoe 88 Dr Lee| Zoe Pass Dr Lee | Zoe Pass Dr Lee |  Yes |
# | Zoe 65 Dr Lee| Zoe Pass Dr Lee | Zoe Pass Dr Lee |  Yes |
# | Zoe 64 Dr Lee| Zoe Fail Dr Lee | Zoe Fail Dr Lee |  Yes |