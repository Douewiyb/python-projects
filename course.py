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
        count=0
        for i in range(len(self.students)):
            count=count+i
        count=count/len(self.students)
        return count

    def top(self):
        high=self.students[len(self.students)-1]
        for h in [len(self.students)-1]:
            if h>=high:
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
    print(len(c.students), c.students[len(c.students)-1].name)
print (c.average(), c.top())
