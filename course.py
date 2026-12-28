students=[]

class Student:
    def __init__(self,name,mark):
        self.name=name
        self.mark=mark

    def grade(self):
        if self.mark>=50:
            return "Pass"
        return "Fail"

class Course:
    def __init__(self,title):
        self.title=title
        self.students=[]

    def add(self, student):
        self.students.append(student)

    def average(self):
        if self.students==[]:
            return "No students"
        count=0
        for i in self.students:
            count=count+i.mark
        count=count/len(self.students)
        return count

    def top(self):
        high=self.students[0]
        for h in self.students:
            if h.mark>high.mark:
                high=h
        return high

with open ("marks.csv","r")as f:
    next(f)
    for line in f:
        parts=line.strip().split(",")
        students.append(Student(parts[0],int(parts[1])))

c=Course("Python")

for q in students:
    c.add(q)
print (f"Average: {c.average()}    Top: {c.top().name} {c.top().mark}")

c2=Course("Test")
c2.add(Student("Mia",91))
c2.add(Student("Zoe",91))
c3=Course("Test2")
c3.add(Student("Ana",72))
t=c2.top()
s=c3.top()

print(f"Top: {s.name} {s.mark}")
print(f"Top: {t.name} {t.mark}")

# |        Input       |           Expected           |              Output          | Pass |
# ===========================================================================================
# | marks.csv          | Average: 74.0    Top: Mia 91 | Average: 74.0    Top: Mia 91 | Yes  |
# | "Ana" 72           | Top: Ana 72                  | Top: Ana 72                  | Yes  |
# | "Mia" 91, "Zoe" 91 | Top: Mia 91                  | Top: Mia 91                  | Yes  |