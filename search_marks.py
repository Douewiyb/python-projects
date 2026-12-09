# Sequential search       (marks.csv)

# Names and marks set as a empty list 
names=[]
marks=[]

# Opens marks.csv, splits names and marks and appends them to the empty list above
with open("marks.csv")as f:
    next(f)
    for lines in f:
        parts=(lines.strip().split(","))
        names.append(parts[0])
        marks.append(parts[1])

# Function below searches for the input name
def find(items, target):
    for i in range(len(items)):
        if items[i]==target:
            return i
    return -1

# Calls function (find) and uses user input to search
inp=input("Enter a name:  ").capitalize()
index=find(names, inp)
if index>=0:
    print(f"{inp} got {marks[index]}")
else:
    print(f"{inp} not found")

# |Input|Expected     |Output       |Pass|
# ========================================
# |sam  |Sam got 72   |Sam got 72   |Yes |
# |kai  |Kai got 64   |Kai got 64   |Yes |
# |may  |May not found|May not found|Yes |